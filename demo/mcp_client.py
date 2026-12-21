"""Bounded independent stdlib wire client; no hosted services or private engines."""
import json
import subprocess
import sys
from run import run
bundle = run()['bundle']
requests = [
 {'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'ivp-wire-demo','version':'0.1'}}},
 {'jsonrpc':'2.0','method':'notifications/initialized'},
 {'jsonrpc':'2.0','id':2,'method':'tools/list'},
 {'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'ivp_validate','arguments':{'bundle':bundle}}},
 {'jsonrpc':'2.0','id':4,'method':'tools/call','params':{'name':'ivp_trace','arguments':{'bundle':bundle,'artifact_id':bundle['artifacts'][-1]['id']}}},
 {'jsonrpc':'2.0','id':5,'method':'tools/call','params':{'name':'ivp_compare','arguments':{'bundle':bundle,'left_id':bundle['assertions'][0]['id'],'right_id':bundle['assertions'][1]['id']}}}
]
result = subprocess.run([sys.executable,'-m','ivp.mcp'],input=''.join(json.dumps(x)+'\n' for x in requests),text=True,capture_output=True,timeout=15,check=True)
responses = [json.loads(line) for line in result.stdout.splitlines()]
assert len(responses)==5 and all('result' in r for r in responses)
assert all(not r['result'].get('isError',False) for r in responses)
assert any(x['kind']=='human' for x in responses[3]['result']['structuredContent']['actors'])
assert responses[4]['result']['structuredContent']['comparable_scope']
print(json.dumps({'passed':True,'responses':len(responses),'tested_tools':['ivp_validate','ivp_trace','ivp_compare'],'transport':'stdio','external_certification':False},sort_keys=True))
