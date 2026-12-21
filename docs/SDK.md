# Python SDK

```python
from pathlib import Path
from ivp import loads, validate, trace, compare, identifier, Store
bundle = validate(loads(Path("examples/seed.json").read_bytes()))
lineage = trace(bundle, bundle["artifacts"][0]["id"])
new_context_actor = identifier()
store = Store("ivp.sqlite")
try:
    store.put(bundle)  # True first insert, False identical replay
    restored = store.get(bundle["id"])
finally:
    store.close()
```

`validate` returns the original valid object, raises ProtocolError on failure, and never evaluates economics. `loads` rejects duplicate keys, over-limit structures and non-finite numbers. `dumps` produces bounded deterministic JSON for the same ordered Python data. `trace` returns reachable artifact IDs, contributions and actors. `compare` returns both full assertions and scope differences, without arithmetic or ranking. Store is local owner-controlled data, not an authenticated service.

For revision, copy a bundle, generate a new bundle ID, set supersedes to the old ID and write it after the prior bundle. Record IDs are scoped to their bundle; an unchanged actor can retain an ID within the same sharing context. Reissue pseudonyms across contexts when linkage is unnecessary. The caller controls what is disclosed.

`ivp.engine.AttributionEngine` is a structural interface: assertions_for(context) returns assertion records. There is no default valuation implementation. Assemble the records into a bundle and validate them. A caller must not treat output as verified merely because the schema passes.

Schemas are shipped as package data in `ivp/schemas`. Alias schemas refer to the bundle's local definitions; configure an offline JSON Schema registry for their identifiers. `https://example.org/ivp/...` identifiers are reserved example names, not hosted retrieval endpoints. The runtime validates the bundled full schema and never downloads references.
