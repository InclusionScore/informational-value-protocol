"""Offline three-process lineage demonstration; synthetic static engine fixtures."""
import json
import subprocess
import sys
from pathlib import Path
from ivp import loads, dumps, validate, trace, compare
ROOT = Path(__file__).resolve().parents[1]
def uid(i):
    return 'urn:uuid:00000000-0000-4000-8000-'+str(i).zfill(12)

def run():
    data = (ROOT/'examples/seed.json').read_text()
    for role in ('collector','analyst','reviewer'):
        proc = subprocess.run([sys.executable,str(ROOT/'demo/worker.py'),role],input=data,text=True,capture_output=True,check=True,timeout=10)
        data = proc.stdout
    bundle = loads(data)
    for i, engine, amount in [(40,'fixture-engine-a','85.00'),(41,'fixture-engine-b','105.00'),(42,'fixture-engine-a',None)]:
        bundle['assertions'].append({'id':uid(i),'target_id':uid(13),'issuer_id':uid(4),'category':'actual-compensation' if amount is None else 'attributable-value','status':'unknown' if amount is None else 'hypothetical','amount':amount,'currency':'USD','financial_basis':'payment' if amount is None else 'net-surplus','scope':'synthetic-example-only','period':{'start':'2026-01-01','end':'2026-12-31'},'engine':{'id':engine,'version':'fixture-1'},'evidence_refs':[],'depends_on':[],'assumptions':['Static synthetic fixture; no valuation model implemented.'],'qualification':'Invented demonstration data, not an actual valuation or payment.'})
    validate(bundle)
    return {'demo':'three deterministic local agent processes; no LLM or private engine','bundle':bundle,'trace':trace(bundle,uid(13)),'comparison':compare(bundle,uid(40),uid(41))}
if __name__ == '__main__':
    print(dumps(run()))
