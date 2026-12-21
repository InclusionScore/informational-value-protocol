# Security policy and threat model

0.1.0a1 is experimental, not production-hardened or independently audited. Use synthetic/public records for evaluation.

## Reporting a vulnerability

Use GitHub's private vulnerability reporting at https://github.com/InclusionScore/informational-value-protocol/security/advisories/new when available. If unavailable, email **JFK@JamesFeltonKeith.com** with subject `IVP security report`. This is the owner-approved application contact, not a separately provisioned mailbox. James Felton Keith is the confirmed responsible human maintainer and oversees report triage with Codex assistance. His commitment is recorded in MAINTAINERS.md; no guaranteed response SLA is promised.

Include the affected version, a minimal synthetic reproduction, impact and suggested mitigation. Do not send passwords, personal datasets or private IVE material. Avoid public disclosure of an unpatched vulnerability; coordinate disclosure with the steward. Supported reporting scope is the latest experimental IVP release and main branch. No bug bounty, payment or production support is offered.

## Threat model

Trust boundaries: untrusted producer -> bounded JSON/schema/semantic validator -> local consumer; MCP host -> stdio process; operator -> owner-only SQLite file. Treat source text, labels and assumptions as data, never model instructions or executable code.

Implemented controls: byte/depth/node/array/string bounds; duplicate-key/non-finite rejection; fixed bundled schema; reference/cycle validation; explicit null handling; stock/flow and compensation-state gates; parameterized SQLite statements; immutable-by-ID application writes;0600 database permissions; symlink rejection; MCP initialization gating and strict argument fields. No URL fetching means the reference tools cannot perform SSRF through a locator. No file/shell/network tool is exposed through MCP. Source URIs are not proof of source integrity.

Not implemented: signatures, issuer authentication, credential management, trusted timestamps, transparency logs, distributed consensus, tenant isolation, access revocation, encrypted storage, formal privacy proofs or causality validation. A local owner can modify SQLite directly; do not call it tamper-proof. A hostile local process can access files allowed by the OS. Dependency audit and adversarial tests reduce risk, not certify absence of vulnerabilities.

Potential abuse: fabricated contributions, Sybil identities, omitted authors, inflated amounts, prompt injection in labels, source poisoning, disclosure by metadata correlation, cyclic/deep graphs and message floods. IVP validation cannot determine whether an economic/legal claim is true. Deployments require authenticated producers, evidence review, budgets and human decisions outside this reference implementation. Never deploy this stdio process behind a public proxy without separate controls and approval.
