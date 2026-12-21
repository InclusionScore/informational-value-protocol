"""One local deterministic agent per process; no model, tool or network calls."""
import sys
from ivp import loads, dumps, validate

def uid(i):
    return 'urn:uuid:00000000-0000-4000-8000-'+str(i).zfill(12)

bundle = validate(loads(sys.stdin.buffer.read(262145)))
role = sys.argv[1]
steps = {'collector':(2,11,10,'curated'),'analyst':(3,12,11,'transformed'),'reviewer':(4,13,12,'reviewed')}
actor, artifact, parent, contribution_role = steps[role]
bundle['artifacts'].append({'id':uid(artifact),'label':'Synthetic '+role+' output','derived_from':[uid(parent)]})
bundle['contributions'].append({'id':uid(artifact+20),'actor_id':uid(actor),'artifact_id':uid(artifact),'role':contribution_role,'recorded_at':'2026-12-18T00:00:00Z','evidence_refs':[uid(parent)],'rights_status':'unknown'})
print(dumps(validate(bundle)))
