# Initial release review

Status: private candidate, not public/open-source release or independent audit.

## Intellectual-property boundary

All implementation files were newly authored in this standalone directory. No private IVE repository, archive, equations, calibration, research papers, dataset or credentials were read/copied. Public financial-intelligence concepts and owner-provided context informed vocabulary only. There are no private-product imports, shared databases, auth/hosting links or production adapters. Examples contain synthetic UUIDs/actors/amounts; public business contact information appears only in the private application draft. A private-repository push is not publication or acceptance of a license.

Static review checks tracked-candidate text for common credential patterns, private implementation paths and cross-product imports. Those checks cannot establish worldwide IP clearance. Owner/legal confirmation of authorship/rights, contributor entity, name/trademark availability, Apache-2.0 grant and LF asset/charter terms remains outstanding. Do not claim this has been legally cleared, patented, validated as an economic standard or accepted by AAIF.

## Security review

Tests exercise malformed and oversized input, cycles/dangling references, revision conflicts, privacy-sensitive extra fields, unknown/null monetary states, accounting boundaries, MCP lifecycle and closed tool arguments. The reference MCP server has no network listener, source fetch, filesystem tool or private-engine executor. SQLite is a local operator-selected store, not a remotely accessible database. A real stdio subprocess client exercises discovery and all three tools.

Findings addressed during development:

- The local Python installation shipped an old build frontend; toolchain dependencies were isolated/pinned in the project virtual environment, leaving system Python unchanged.
- Initial source packaging omitted demo/documentation; MANIFEST.in now includes the source-release materials. Wheel schema data and fresh installation are separately checked.
- Large direct Python strings could be serialized before the byte bound; an early scalar-size check now rejects them.

OSV dependency-audit.json records the actual date, versions and response: no advisory matches for the six pinned runtime dependency versions at that query. This is not a source audit, a guarantee, or a scan of the Python interpreter/build chain. Local tests used Python3.9.6, a legacy host interpreter; a patched supported interpreter/platform matrix and independent MCP host review remain required before production use. No paid scanner was activated.

Residual limits: actors/rights/economic assertions are unauthenticated claims; no cryptographic tamper evidence or identity binding. Pseudonyms can be reidentified through metadata. An operator can edit the local database directly. Money/source validity, legal rights and causal attribution require independent evidence and governance. Host-side time/total-call/storage budgets remain the deployer's responsibility. No production multi-tenant/remote security claim.

## Unsupported-claim review

README, specification and application consistently separate implemented payload validation/lineage from planned interoperability/adoption. Demo agents are deterministic processes, not external AI models. Mock engines supply static hypothetical fixtures, not IVE valuations. Formal AAIF submission, public licensing, public CI, package registry publication, external adoption, confirmed sponsors and independent maintainers are not claimed. All27 official form fields are addressed; unresolved mandatory legal fields are explicitly flagged, not invented.

## Release gate

Owner must approve exact commit, new-code rights/licensing and public visibility before publication. An authorized signatory must separately decide contact disclosure, contributing legal entity, IVP-specific assets/trademark transfer and LF charter. Private IVE/media/personal accounts are excluded. Public source availability, an active human maintainer, security contact and public validation/contribution evidence remain admission gaps. No AAIF issue, agreement or paid service has been submitted/activated.
