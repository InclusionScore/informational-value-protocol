"""Offline bounded release checks; no credentials, network or legal certification."""
import json
import re
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
excluded = {'.venv','.git','dist','build','__pycache__'}
paths=[p for p in ROOT.rglob('*') if p.is_file() and not any(x in excluded or x.endswith('.egg-info') for x in p.relative_to(ROOT).parts)]
patterns=[r'gh[pousr]_[A-Za-z0-9]{30,}',r'sk_(?:live|test)_[A-Za-z0-9]{16,}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'AKIA[0-9A-Z]{16}']
def scan(text,label):
    for pattern in patterns:
        assert not re.search(pattern,text), 'Potential secret in '+label
for p in paths:
    assert not p.is_symlink(), f'Symlink excluded from release: {p.name}'
    text=p.read_text(errors='strict');scan(text,str(p.relative_to(ROOT)))
    if p.suffix=='.py' and 'tests' not in p.parts and 'scripts' not in p.parts:
        assert '/Volumes/' not in text and '/Users/jfkii/' not in text, 'Private local path in implementation'
        assert not re.search(r'(?:from|import)\s+(?:ive|ydtw|inclusionscore)(?:[.\s]|$)',text,re.I), 'Cross-product code import'
answers=json.loads((ROOT/'docs/aaif/application-fields.json').read_text())
labels=json.loads((ROOT/'docs/aaif/template-fields.json').read_text())
assert set(answers)==set(labels), 'Every official template field must be answered'
assert all(isinstance(v,str) and v.strip() for v in answers.values())
assert 'Apache License' in (ROOT/'LICENSE').read_text() and 'Version 2.0' in (ROOT/'LICENSE').read_text()
assert 'Apache License 2.0' in answers['License']
assert 'IVP-specific' in answers['Trademark and accounts']
assert 'InclusionScore assets' in (ROOT/'docs/aaif/ASSET_SCOPE.md').read_text()
# Reachable history is published with Git; check it as well as current files.
history_blobs=0
if (ROOT/'.git').exists():
    objects=subprocess.check_output(['git','rev-list','--objects','--all'],cwd=str(ROOT),text=True).splitlines()
    for row in objects:
        oid=row.split(' ',1)[0]
        if subprocess.check_output(['git','cat-file','-t',oid],cwd=str(ROOT),text=True).strip()=='blob':
            raw=subprocess.check_output(['git','cat-file','blob',oid],cwd=str(ROOT))
            scan(raw.decode('utf-8',errors='strict'), 'reachable Git blob '+oid);history_blobs+=1
print(json.dumps({'files_checked':len(paths),'history_blobs_checked':history_blobs,'template_fields_answered':len(labels),'secret_patterns':'no matches','private_import_patterns':'no matches','license_status':'Apache-2.0-active','scope':'bounded static checks, not proof of IP clearance or absence of vulnerabilities'},sort_keys=True))
