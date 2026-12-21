"""Bounded validation, lineage, assertion comparison and local immutable storage."""
import json
import os
import sqlite3
import uuid
from datetime import date
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

MAX_BYTES = 262144
MAX_DEPTH = 24
class ProtocolError(ValueError):
    pass

def identifier():
    """Generate a fresh context-local pseudonym; never hash a personal identifier."""
    return "urn:uuid:" + str(uuid.uuid4())

def _bounded(value):
    stack = [(value, 0)]
    nodes = 0
    while stack:
        v, depth = stack.pop()
        nodes += 1
        if isinstance(v, str) and len(v) > MAX_BYTES:
            raise ProtocolError("string size limit exceeded")
        if depth > MAX_DEPTH or nodes > 20000:
            raise ProtocolError("structure limit exceeded")
        if isinstance(v, dict):
            if not all(isinstance(k, str) for k in v):
                raise ProtocolError("object keys must be strings")
            stack.extend((x, depth + 1) for x in v.values())
        elif isinstance(v, list):
            stack.extend((x, depth + 1) for x in v)

def _pairs(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ProtocolError("duplicate JSON key")
        result[k] = v
    return result

def _constant(_):
    raise ProtocolError("non-finite JSON number")

def loads(data):
    if not isinstance(data, (str, bytes)):
        raise ProtocolError("expected UTF-8 JSON")
    try:
        if isinstance(data, bytes):
            data = data.decode("utf-8", errors="strict")
        if len(data.encode("utf-8")) > MAX_BYTES:
            raise ProtocolError("payload limit exceeded")
        value = json.loads(data, object_pairs_hook=_pairs, parse_constant=_constant)
        _bounded(value)
        return value
    except (UnicodeError, RecursionError, ValueError) as exc:
        raise ProtocolError(str(exc)) from None

def dumps(value):
    _bounded(value)
    try:
        result = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    except (TypeError, ValueError, RecursionError):
        raise ProtocolError("not an interoperable JSON value") from None
    if len(result.encode()) > MAX_BYTES:
        raise ProtocolError("payload limit exceeded")
    return result

_SCHEMA = json.loads((Path(__file__).parent / "schemas/bundle.schema.json").read_text())
_VALIDATOR = Draft202012Validator(_SCHEMA, format_checker=FormatChecker())

def validate(bundle):
    """Validate shape + referential/epistemic constraints; never verify financial truth."""
    dumps(bundle)
    errors = sorted(_VALIDATOR.iter_errors(bundle), key=lambda e: str(list(e.path)))
    if errors:
        raise ProtocolError("schema: " + errors[0].message[:300])
    groups = [bundle[k] for k in ("actors", "artifacts", "contributions", "assertions")]
    records = [x for group in groups for x in group]
    ids = [bundle['id']] + [x['id'] for x in records]
    if len(ids) != len(set(ids)):
        raise ProtocolError("IDs must be unique across all record types")
    if bundle.get('supersedes') in ids:
        raise ProtocolError("supersedes must identify an external prior bundle")
    actors = {x['id']: x for x in bundle['actors']}
    artifacts = {x['id']: x for x in bundle['artifacts']}
    contributions = {x['id']: x for x in bundle['contributions']}
    assertions = {x['id']: x for x in bundle['assertions']}
    for x in bundle['artifacts']:
        if any(p not in artifacts for p in x['derived_from']):
            raise ProtocolError("missing artifact parent")
    def dag(mapping, parents):
        done = set()
        def visit(key, active):
            if key in active:
                raise ProtocolError("cyclic provenance or assertion dependencies")
            if len(active) >= 128:
                raise ProtocolError("lineage depth limit exceeded")
            if key not in done:
                for parent in parents(mapping[key]):
                    visit(parent, active | {key})
                done.add(key)
        for key in mapping:
            visit(key, set())
    dag(artifacts, lambda x: x['derived_from'])
    for x in bundle['contributions']:
        if x['actor_id'] not in actors or x['artifact_id'] not in artifacts:
            raise ProtocolError("unknown contribution actor/artifact")
        if any(v not in artifacts for v in x['evidence_refs']):
            raise ProtocolError("unknown evidence reference")
    for x in bundle['assertions']:
        if x['target_id'] not in {**artifacts, **contributions} or x['issuer_id'] not in actors:
            raise ProtocolError("unknown assertion target/issuer")
        if any(v not in artifacts for v in x['evidence_refs']) or any(v not in assertions for v in x['depends_on']):
            raise ProtocolError("unknown assertion reference")
        if (x['status'] == 'unknown') != (x['amount'] is None):
            raise ProtocolError("unknown must have null amount; known amount needs explicit status")
        if x['status'] == 'reported' and not x['evidence_refs']:
            raise ProtocolError("reported assertion needs evidence references")
        if x['category'] == 'actual-compensation' and x['status'] not in ('reported', 'unknown'):
            raise ProtocolError("actual compensation cannot be hypothetical or inferred")
        if x['category'] == 'proposed-participation' and x['status'] not in ('hypothetical', 'unknown'):
            raise ProtocolError("proposed participation is not a reported entitlement")
        period = x['period']
        if 'start' in period and date.fromisoformat(period['start']) > date.fromisoformat(period['end']):
            raise ProtocolError("reversed reporting period")
        if x['financial_basis'] == 'asset-stock' and 'as_of' not in period:
            raise ProtocolError("asset stock requires as_of date")
        if x['financial_basis'] != 'asset-stock' and 'as_of' in period:
            raise ProtocolError("non-stock assertion requires exact period")
        if x['category'] == 'remaining-gap' and x['amount'] is not None:
            matched = [assertions[v] for v in x['depends_on'] if assertions[v]['category'] == 'actual-compensation']
            if not matched or any(v['status'] != 'reported' or v['amount'] is None or any(v[k] != x[k] for k in ('scope','period','currency','target_id')) for v in matched):
                raise ProtocolError("known gap requires explicitly reported, scope-matched compensation")
    dag(assertions, lambda x: x['depends_on'])
    return bundle

def trace(bundle, artifact_id):
    validate(bundle)
    artifacts = {x['id']: x for x in bundle['artifacts']}
    if artifact_id not in artifacts:
        raise ProtocolError("unknown artifact")
    visited, pending = set(), [artifact_id]
    while pending:
        key = pending.pop()
        if key not in visited:
            visited.add(key)
            pending.extend(artifacts[key]['derived_from'])
    contributions = [x for x in bundle['contributions'] if x['artifact_id'] in visited]
    actor_ids = {x['actor_id'] for x in contributions}
    return {'artifact_ids': sorted(visited), 'contributions': contributions,
            'actors': [x for x in bundle['actors'] if x['id'] in actor_ids],
            'qualification': 'Recorded lineage only; not causal attribution, ownership or proof of truth.'}

def compare(bundle, left_id, right_id):
    validate(bundle)
    records = {x['id']: x for x in bundle['assertions']}
    if left_id not in records or right_id not in records:
        raise ProtocolError("unknown assertion")
    left, right = records[left_id], records[right_id]
    fields = ('target_id','category','currency','financial_basis','scope','period','status')
    differences = [k for k in fields if left[k] != right[k]]
    return {'comparable_scope': not differences, 'scope_differences': differences,
            'left': left, 'right': right, 'qualification': 'No ranking, aggregation or endorsement; methods may disagree.'}

class Store:
    """Caller-selected local database; not a multi-tenant service or audit-proof ledger."""
    def __init__(self, path):
        path = Path(path)
        if path.is_symlink():
            raise ProtocolError("database symlinks are not supported")
        fd = os.open(str(path), os.O_CREAT | os.O_RDWR | getattr(os, 'O_NOFOLLOW', 0), 0o600)
        os.close(fd)
        os.chmod(str(path), 0o600)
        self.db = sqlite3.connect(str(path))
        self.db.execute('CREATE TABLE IF NOT EXISTS bundles (id TEXT PRIMARY KEY, body TEXT NOT NULL)')
        self.db.commit()
    def put(self, bundle):
        validate(bundle)
        body = dumps(bundle)
        prior = self.db.execute('SELECT body FROM bundles WHERE id=?', (bundle['id'],)).fetchone()
        if prior:
            if prior[0] != body:
                raise ProtocolError("immutable bundle ID conflict")
            return False
        supersedes = bundle.get('supersedes')
        if supersedes and not self.db.execute('SELECT 1 FROM bundles WHERE id=?', (supersedes,)).fetchone():
            raise ProtocolError("prior revision must exist in this store")
        with self.db:
            self.db.execute('INSERT INTO bundles VALUES (?,?)', (bundle['id'], body))
        return True
    def get(self, bundle_id):
        row = self.db.execute('SELECT body FROM bundles WHERE id=?', (bundle_id,)).fetchone()
        if not row:
            raise ProtocolError("bundle not found")
        return validate(loads(row[0]))
    def close(self):
        self.db.close()
