import copy
import importlib.util
import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from ivp import validate, loads, dumps, trace, compare, identifier, Store, ProtocolError
from ivp.mcp import Session, serve, MAX_BYTES
from jsonschema import Draft202012Validator
import io
ROOT = Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('ivp_demo',ROOT/'demo/run.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)
class ProtocolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result=demo.run()
    def setUp(self):
        self.b=copy.deepcopy(self.result['bundle'])
    def bad(self):
        with self.assertRaises(ProtocolError): validate(self.b)

    def test_scalar_string_bound(self):
        with self.assertRaises(ProtocolError): dumps('x'*262145)
    def test_known_gap_wrong_period_rejected(self):
        self.b['assertions'][2].update(amount='1',status='reported',evidence_refs=[demo.uid(10)])
        self.b['assertions'][0].update(category='remaining-gap',depends_on=[demo.uid(42)],period={'start':'2025-01-01','end':'2025-12-31'})
        self.bad()
    def test_known_gap_matching_report_allowed(self):
        self.b['assertions'][2].update(amount='1',status='reported',evidence_refs=[demo.uid(10)])
        self.b['assertions'][0].update(category='remaining-gap',depends_on=[demo.uid(42)])
        validate(self.b)  # formula is explicitly outside protocol validation
    def test_record_limit(self):
        self.b['actors'] = [dict(self.b['actors'][0],id=identifier()) for _ in range(101)]
        self.bad()
    def test_non_json_python_object(self):
        with self.assertRaises(ProtocolError): dumps({'x':set()})

    def test_demo_reproducible(self): self.assertEqual(demo.run(),self.result)
    def test_three_agent_outputs(self): self.assertEqual(len(self.b['artifacts']),4)
    def test_human_lineage(self): self.assertIn('human',{x['kind'] for x in trace(self.b,demo.uid(13))['actors']})
    def test_all_contributions_retained(self): self.assertEqual(len(trace(self.b,demo.uid(13))['contributions']),4)
    def test_independent_engine_comparison(self): self.assertTrue(compare(self.b,demo.uid(40),demo.uid(41))['comparable_scope'])
    def test_currency_mismatch(self): self.b['assertions'][1]['currency']='EUR';self.assertFalse(compare(self.b,demo.uid(40),demo.uid(41))['comparable_scope'])
    def test_period_mismatch(self): self.b['assertions'][1]['period']['end']='2025-12-31';self.bad()
    def test_basis_mismatch(self): self.b['assertions'][1]['financial_basis']='gross-revenue';self.assertFalse(compare(self.b,demo.uid(40),demo.uid(41))['comparable_scope'])
    def test_unknown_compensation_null(self): self.assertIsNone(validate(self.b)['assertions'][2]['amount'])
    def test_unknown_cannot_be_zero(self): self.b['assertions'][2]['amount']='0';self.bad()
    def test_explicit_zero_needs_evidence(self): self.b['assertions'][2].update(amount='0',status='reported');self.bad()
    def test_explicit_evidenced_zero_allowed(self): self.b['assertions'][2].update(amount='0',status='reported',evidence_refs=[demo.uid(10)]);validate(self.b)
    def test_hypothetical_not_actual(self): self.b['assertions'][2].update(amount='1',status='hypothetical');self.bad()
    def test_proposed_not_reported(self): self.b['assertions'][0].update(category='proposed-participation',status='reported',evidence_refs=[demo.uid(10)]);self.bad()
    def test_gap_needs_matched_compensation(self): self.b['assertions'][0]['category']='remaining-gap';self.bad()
    def test_unknown_gap_allowed(self): self.b['assertions'][0].update(category='remaining-gap',amount=None,status='unknown');validate(self.b)
    def test_unknown_evidence_reference(self): self.b['assertions'][0]['evidence_refs']=[identifier()];self.bad()
    def test_unknown_issuer(self): self.b['assertions'][0]['issuer_id']=identifier();self.bad()
    def test_unknown_target(self): self.b['assertions'][0]['target_id']=identifier();self.bad()
    def test_duplicate_ids_across_types(self): self.b['artifacts'][0]['id']=self.b['actors'][0]['id'];self.bad()
    def test_missing_artifact_parent(self): self.b['artifacts'][1]['derived_from']=[identifier()];self.bad()
    def test_artifact_cycle(self): self.b['artifacts'][0]['derived_from']=[demo.uid(13)];self.bad()
    def test_assertion_cycle(self): self.b['assertions'][0]['depends_on']=[demo.uid(41)];self.b['assertions'][1]['depends_on']=[demo.uid(40)];self.bad()
    def test_self_revision(self): self.b['supersedes']=self.b['id'];self.bad()
    def test_float_amount_rejected(self): self.b['assertions'][0]['amount']=85.0;self.bad()
    def test_exponent_amount_rejected(self): self.b['assertions'][0]['amount']='1e9';self.bad()
    def test_boolean_amount_rejected(self): self.b['assertions'][0]['amount']=True;self.bad()
    def test_extra_fields_rejected(self): self.b['private_model']='do-not-export';self.bad()
    def test_nested_extra_fields_rejected(self): self.b['actors'][0]['email']='private@example.invalid';self.bad()
    def test_remote_reference_not_resolved(self): self.b['$ref']='https://example.invalid/private';self.bad()
    def test_bad_version(self): self.b['protocol_version']='9.0';self.bad()
    def test_invalid_date(self): self.b['assertions'][0]['period']['start']='2026-02-30';self.bad()
    def test_stock_requires_point_date(self): self.b['assertions'][0]['financial_basis']='asset-stock';self.bad()
    def test_flow_rejects_point_date(self): self.b['assertions'][0]['period']={'as_of':'2026-01-01'};self.bad()
    def test_valid_stock(self): self.b['assertions'][0].update(financial_basis='asset-stock',period={'as_of':'2026-01-01'});validate(self.b)
    def test_bad_identifier(self): self.b['actors'][0]['id']='person@example.invalid';self.bad()
    def test_uuid_unlinked(self): self.assertNotEqual(identifier(),identifier())
    def test_payload_bound(self):
        with self.assertRaises(ProtocolError): loads(' '*262145)
    def test_depth_bound(self):
        with self.assertRaises(ProtocolError): loads('['*30+'0'+']'*30)
    def test_duplicate_json_keys(self):
        with self.assertRaises(ProtocolError): loads('{"a":1,"a":2}')
    def test_nonfinite_json(self):
        with self.assertRaises(ProtocolError): loads('{"a":NaN}')
    def test_invalid_utf8(self):
        with self.assertRaises(ProtocolError): loads(b'\xff')
    def test_json_roundtrip(self): self.assertEqual(loads(dumps(self.b)),self.b)
    def test_trace_unknown_artifact(self):
        with self.assertRaises(ProtocolError): trace(self.b,identifier())
    def test_compare_unknown_assertion(self):
        with self.assertRaises(ProtocolError): compare(self.b,identifier(),demo.uid(40))
    def test_store_idempotent_immutable_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'evidence.sqlite';s=Store(path)
            try:
                self.assertTrue(s.put(self.b));self.assertFalse(s.put(self.b));self.assertEqual(s.get(self.b['id']),self.b)
                changed=copy.deepcopy(self.b);changed['actors'][0]['label']='changed'
                with self.assertRaises(ProtocolError):s.put(changed)
                changed['supersedes']=self.b['id'];changed['id']=identifier();self.assertTrue(s.put(changed));self.assertEqual(s.get(self.b['id']),self.b)
                self.assertEqual(stat.S_IMODE(path.stat().st_mode),0o600)
            finally:s.close()
    def test_store_missing_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            s=Store(Path(tmp)/'db');self.b['supersedes']=identifier()
            try:
                with self.assertRaises(ProtocolError):s.put(self.b)
            finally:s.close()
    def test_store_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/'target';target.touch();path=Path(tmp)/'link';path.symlink_to(target)
            with self.assertRaises(ProtocolError):Store(path)
    def test_schema_is_valid_202012(self):
        for path in (ROOT/'src/ivp/schemas').glob('*.json'): Draft202012Validator.check_schema(json.loads(path.read_text()))
    def test_cli_validate(self):
        r=subprocess.run([sys.executable,'-m','ivp.cli','validate',str(ROOT/'examples/seed.json')],capture_output=True,text=True);self.assertEqual(r.returncode,0);self.assertTrue(json.loads(r.stdout)['valid'])
    def test_cli_failure_exit(self):
        r=subprocess.run([sys.executable,'-m','ivp.cli','validate','/no-such-file'],capture_output=True,text=True);self.assertEqual(r.returncode,2)

class MCPTests(unittest.TestCase):
    def setUp(self): self.s=Session()
    def call(self,method,params=None,id=1): return self.s.handle({'jsonrpc':'2.0','id':id,'method':method,'params':params or {}})
    def ready(self):
        self.call('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}})
        self.s.handle({'jsonrpc':'2.0','method':'notifications/initialized'})
    def test_initialize(self):
        r=self.call('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}});self.assertEqual(r['result']['protocolVersion'],'2025-11-25')
    def test_version_fallback(self):
        r=self.call('initialize',{'protocolVersion':'2099-01-01','capabilities':{},'clientInfo':{'name':'test','version':'1'}});self.assertEqual(r['result']['protocolVersion'],'2025-11-25')
    def test_tools_before_initialize(self):self.assertEqual(self.call('tools/list')['error']['code'],-32002)
    def test_initialization_notification_required(self):self.call('initialize',{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'test','version':'1'}});self.assertEqual(self.call('tools/list')['error']['code'],-32002)
    def test_tool_discovery(self):self.ready();self.assertEqual(len(self.call('tools/list')['result']['tools']),3)
    def test_ping(self):self.assertEqual(self.call('ping')['result'],{})
    def test_reinitialize_rejected(self):self.ready();self.assertIn('error',self.call('initialize'))
    def test_invalid_initialize(self):self.assertEqual(self.call('initialize')['error']['code'],-32602)
    def test_unknown_method(self):self.ready();self.assertEqual(self.call('execute-private-engine')['error']['code'],-32601)
    def test_unknown_tool(self):self.ready();self.assertEqual(self.call('tools/call',{'name':'read_file','arguments':{}})['error']['code'],-32602)
    def test_unknown_notification_no_response(self):self.assertIsNone(self.s.handle({'jsonrpc':'2.0','method':'notifications/unknown'}))
    def test_invalid_request(self):self.assertEqual(self.s.handle([])['error']['code'],-32600)
    def test_invalid_id(self):self.assertEqual(self.call('ping',id=True)['error']['code'],-32600)
    def test_validate_tool(self):
        self.ready();b=loads((ROOT/'examples/seed.json').read_text());self.assertFalse(self.call('tools/call',{'name':'ivp_validate','arguments':{'bundle':b}})['result']['isError'])
    def test_invalid_bundle_error_no_echo(self):
        self.ready();r=self.call('tools/call',{'name':'ivp_validate','arguments':{'bundle':{'secret':'do-not-echo'}}});self.assertTrue(r['result']['isError']);self.assertNotIn('do-not-echo',dumps(r))
    def test_extra_tool_arguments(self):self.ready();self.assertIn('error',self.call('tools/call',{'name':'ivp_validate','arguments':{'bundle':{},'path':'/etc/passwd'}}))
    def test_parse_error(self):
        out=io.StringIO();serve(io.BytesIO(b'{broken\n'),out);self.assertEqual(json.loads(out.getvalue())['error']['code'],-32700)
    def test_oversize_session_closes(self):
        out=io.StringIO();serve(io.BytesIO(b'x'*(MAX_BYTES+2)+b'\n'),out);self.assertEqual(len(out.getvalue().splitlines()),1)
    def test_real_stdio_process_lifecycle(self):
        messages=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'wire-test','version':'1'}}},{'jsonrpc':'2.0','method':'notifications/initialized'},{'jsonrpc':'2.0','id':2,'method':'tools/list'}]
        r=subprocess.run([sys.executable,'-m','ivp.mcp'],input='\n'.join(json.dumps(x) for x in messages)+'\n',capture_output=True,text=True,timeout=10);self.assertEqual(r.returncode,0);lines=r.stdout.splitlines();self.assertEqual(len(lines),2);self.assertEqual(json.loads(lines[1])['id'],2);self.assertEqual(r.stderr,'')
if __name__=='__main__': unittest.main()
