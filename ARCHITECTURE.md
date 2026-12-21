# Architecture

```
Independent human/agent systems -> IVP JSON bundles -> local validator/SDK
                                                  -> trace/compare
                                                  -> optional local SQLite store
MCP client -> stdio JSON-RPC -> same validator and read-only supplied-bundle tools
External valuation engines -> independently supplied assertion records (no model execution)
```

The five JSON schemas describe a single closed interchange core. `sdk.py` supplies bounded decoding, referential validation, cycle detection, accounting-state constraints and local storage. `mcp.py` exposes only supplied-bundle operations. `cli.py` reads explicit local operator paths; these are never accepted as MCP tool arguments. The three demo workers are separate deterministic subprocesses; they share a JSON contract, not a running private engine.

## Proprietary boundary

IVP uses general concepts already visible in public financial intelligence: sources, exact financial periods, distinct stocks/flows, assumptions and null unknown compensation. No existing IVE source, archives, formulas, model coefficients, datasets or credentials were read or copied to implement this repository. No YDTW source modules or databases were imported. Public research informs use cases, not technical dependencies or an offer of proprietary IP.

An external engine implements the Python `AttributionEngine` interface or independently produces the same assertion JSON. Production integrations should run private engines outside IVP with their own authorization and explicit export allowlists. A private engine can return an amount and method-version handle without disclosing source code or proprietary computational logic. No real IVE adapter is implemented or claimed. Mock engine fixtures only exercise interchange.

## Decisions

1. Payload-first, engine-neutral; no universal attribution formula.
2. Decimal strings and distinct financial bases; unknown is null.
3. Contextual random UUID identifiers; no personal-identifier hashing or central identity registry.
4. Strict closed schemas and bounded DAGs; no executable extension/plugin field.
5. Offline stdio MCP for initial release; no cloud account, credentials or listener.
6. Owner-controlled SQLite for reference persistence only. No SaaS authentication or shared tenant claim.
7. Proposed permissive licensing stays gated pending owner rights and legal approval.
8. Standalone IVP repository under the existing authenticated GitHub account; Keith Institute designated contributor, with exact legal/signatory details separately verified before application submission.

These decisions may change through the documented specification review process. Native provenance mappings to W3C PROV, OpenLineage or other standards need independent design review; present relations are conceptual, not certified mappings.
