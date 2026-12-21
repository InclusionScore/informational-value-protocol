"""Offline publication-candidate checks. No credentials, remote calls or licensing."""
import json
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
excluded = {'.venv','.git','dist','build','__pycache__'}
paths=[p for p in ROOT.rglob('*') if p.is_file() and not any(x in excluded or x.endswith('.egg-info') for x in p.relative_to(ROOT).parts)]
for p in paths:
    assert not p.is_symlink(), f'Symlink excluded from release: {p.name}'
    text=p.read_text(errors='strict')
    for pattern in [r'gh[pousr]_[A-Za-z0-9]{30,}',r'sk_(?:live|test)_[A-Za-z0-9]{16,}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'AKIA[0-9A-Z]{16}']:
        assert not re.search(pattern,text), f'Potential secret in {p.relative_to(ROOT)}'
    if p.suffix=='.py' and 'tests' not in p.parts and 'scripts' not in p.parts:
        assert '/Volumes/' not in text and '/Users/jfkii/' not in text, 'Private local path in implementation'
        assert not re.search(r'(?:from|import)\s+(?:ive|ydtw|inclusionscore)(?:[.\s]|$)',text,re.I), 'Cross-product code import'
answers=json.loads((ROOT/'docs/aaif/application-fields.json').read_text())
labels=json.loads((ROOT/'docs/aaif/template-fields.json').read_text())
assert set(answers)==set(labels), 'Every official template field must be answered'
assert all(isinstance(v,str) and v.strip() for v in answers.values())
assert '[x]' not in answers['Trademark and accounts'], 'Do not accept legal transfer terms'
assert 'not' in answers['License'].lower(), 'Draft license status must be explicit'
print(json.dumps({'files_checked':len(paths),'template_fields_answered':len(labels),'secret_patterns':'no matches','private_import_patterns':'no matches','license_status':'proposed-only','scope':'bounded static checks, not proof of IP clearance or absence of vulnerabilities'},sort_keys=True))
