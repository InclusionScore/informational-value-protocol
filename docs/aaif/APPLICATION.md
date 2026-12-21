# AAIF project proposal — public application draft, NOT SUBMITTED

All 27 official template fields are answered. Public Apache-2.0 release, CI and private security reporting are verified. Exact legal/signatory information and an explicit human-maintainer commitment remain required before filing.

## Project Name

Informational Value Protocol (IVP)

## Project Description

IVP is a new experimental interchange protocol for human/agent informational contributions, artifact lineage and economic assertions. Version0.1.0a1 implements closed JSON schemas, a Python SDK, local SQLite revision storage, a stdio MCP binding and a synthetic three-process agent demo. It preserves distinctions between reported anchors, estimates, proposed participation and actual compensation. It neither values contributions nor establishes ownership or entitlements. Initiated at James Felton Keith’s request in December2026, informed by general informational-economics research and public financial-intelligence concepts. Newly authored, with no imported private IVE implementation or datasets. No prior adoption history is claimed.

## Preferred Lifecycle Stage

Sandbox. Requested by Keith Institute; no admission or endorsement claimed.

## Alignment with AAIF Mission

IVP aims to improve interoperable accounting and traceability across agent workflows. Human and agent records share an engine-neutral schema; competing economic assertions remain distinct and contestable. A private valuation vendor can supply an assertion without controlling the protocol or disclosing its algorithms. Neutral governance is proposed; external community validation and adoption remain future work.

## Relation to Existing AAIF Projects

Implemented: tools-only MCP2025-11-25 stdio binding using initialization, ping, tools/list and tools/call; tested with a local independent stdlib wire client. Potential consumers include MCP-compatible agents; no goose, AGENTS.md execution integration or external host certification is claimed. The protocol is a payload layer, not a replacement transport or agent framework. CAX and sources-lib submissions were reviewed as adjacent interoperability proposals; no collaboration, acceptance status or endorsement is inferred. A2A, W3C PROV/OpenLineage mappings and independent implementations are planned, not implemented.

## Example Use Cases and Evidence of Adoption

Implemented demonstration: synthetic human context passes through collector, analyst and reviewer in three separate deterministic Python processes. Trace reaches the human input and all agent outputs. Two mock engine assertions coexist and are compared without ranking; compensation stays null. Reproduce with python demo/run.py and python demo/mcp_client.py. These are local fixtures, not LLM inference, real valuations, customer pilots or production adoption. Intended users: agent integrators, provenance systems, creator/worker representatives and independent economic analysts. No documented external interest or unaffiliated production adopters yet. See https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/THESIS.md.

## Technical Committee Sponsor (if identified)

None identified or contacted. No sponsor endorsement or mentorship commitment claimed.

## GitHub Repository URL

https://github.com/InclusionScore/informational-value-protocol

## License

Apache License 2.0, activated with explicit owner approval December 21, 2026 for newly authored IVP code, specifications and synthetic examples. See https://github.com/InclusionScore/informational-value-protocol/blob/main/LICENSE and NOTICE. Proprietary IVE and unrelated material are excluded and were not imported.

## Governance Model

Founding stewardship by James Felton Keith for Keith Institute; public issue/PR and RFC process with recorded decisions, conflicts and committer criteria. Single-steward and agent-assisted development limitations are explicit. See https://github.com/InclusionScore/informational-value-protocol/blob/main/GOVERNANCE.md. Owner agrees in principle to the LF technical charter and IVP-specific transfer upon acceptance; no agreement executed.

## CI/CD & Release Workflow

Public GitHub Actions runs on main pushes, pull requests and manual dispatch: pinned official action SHAs, Linux/Python3.11 and3.12, read-only token, no secrets/deployment, ten-minute job timeouts and seven-day artifacts. Both jobs pass the 75-test suite, deterministic three-process fixture comparison, independent stdio MCP tool smoke test, static release checks and wheel/sdist build. Verified run: https://github.com/InclusionScore/informational-value-protocol/actions/runs/50841130013. Local fresh-wheel CLI/MCP smoke tests also pass. Releases use annotated experimental tags with wheel/sdist/checksums; no PyPI upload or automatic deployment. https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/RELEASE.md

## Public-Facing Contribution Process for Specifications

Issues and pull requests, Apache-2.0 contribution terms, own DCO 1.1 sign-off, AI-assistance disclosure, reproducible tests, seven-day normative discussion and versioned breaking changes. Maintainers record single-maintainer review exceptions. No external contributions claimed. https://github.com/InclusionScore/informational-value-protocol/blob/main/CONTRIBUTING.md

## Publicly Accessible Issue Tracker

https://github.com/InclusionScore/informational-value-protocol/issues

## External Project Dependencies

Runtime: Python standard library (PSF license), jsonschema4.25.1 (MIT), attrs (MIT), jsonschema-specifications (MIT), referencing (MIT), rpds-py (MIT), typing_extensions (PSF-2.0). Exact installed versions and metadata are in dependency-inventory.json and requirements-runtime.lock. Build-only tools are separately pinned in requirements-dev.lock. MCP wire binding is newly written; no official MCP SDK is bundled. No commercial IVE, YDTW database, hosted service, paid API or private dataset dependency.

## Maintainers & Contributors

Founding steward and application contact: James Felton Keith, Keith Institute. Repository administrative account: @InclusionScore; initial commits and release engineering are agent-assisted under owner direction, not independent human adoption. Explicit ongoing human technical-maintainer/security-monitoring commitment is pending confirmation before submission. No additional maintainers, unaffiliated contributors or sponsor are claimed. https://github.com/InclusionScore/informational-value-protocol/blob/main/MAINTAINERS.md; https://github.com/InclusionScore/informational-value-protocol/commits/main

## Leadership Team & Decision Process

James Felton Keith is the owner-designated founding steward and application contact for Keith Institute. Technical changes follow public issues/PRs and documented rationale; owner reserves legal, expenditure, appointment/access and material licensing decisions. No TSC or independent committee is claimed. Exact corporate signing title/authority remains a required pre-submission verification.

## Lifecycle Stage Evidence

https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/THESIS.md provides the Sandbox pre-adoption case and intended users; https://github.com/InclusionScore/informational-value-protocol/blob/main/ROADMAP.md sets 12-month milestones. Working implementation, tests and synthetic demo exist; Apache-2.0/public release authorized. Human-maintainer commitment and legal/signatory details are being verified before submission. No unaffiliated production adoption or Growth-stage multi-organization history is claimed. TC/GB votes, legal execution and onboarding are admission steps not yet completed.

## Security

Strict bounded JSON/schema/semantic validation, duplicate-key/non-finite rejection, reference/cycle checks, decimal-string money and null semantics; no automatic URL fetch; no MCP filesystem/shell/network tools; initialization/argument gates; parameterized SQLite,0600 local file permissions and immutable-by-ID application revisions. Tests include malformed inputs and a real stdio subprocess exchange. Local pattern/dependency checks are recorded, not an independent audit, certification or OpenSSF badge. No signatures, authenticated identity, remote authorization, encryption, production multi-tenancy or tamper-proof log. See https://github.com/InclusionScore/informational-value-protocol/blob/main/SECURITY.md and https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/RELEASE_REVIEW.md.

## Website URL

https://github.com/InclusionScore/informational-value-protocol (project documentation home; no separate hosted website or database).

## Documented Governance Practices (if any)

https://github.com/InclusionScore/informational-value-protocol/blob/main/GOVERNANCE.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/CONTRIBUTING.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/CODE_OF_CONDUCT.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/MAINTAINERS.md. Open participation is documented; independent community governance is not claimed.

## Links to Social Media Accounts

No IVP-specific social accounts exist. Existing personal/publication accounts are not IVP assets and are not offered for transfer.

## Trademark and accounts

- [x] If the project is accepted, I agree to transfer all project trademarks and accounts to the Linux Foundation under the contribution agreement.

Owner authorization is explicitly limited to IVP-specific project marks and assets. See https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/ASSET_SCOPE.md. No proprietary IVE, preexisting Keith Institute IP, InclusionScore assets, hosting identity, unrelated website or personal account is offered. Exact scope remains subject to an execution-ready LF agreement; no agreement signed or transfer completed.

## Details of Existing Financial Sponsorship

No external financial sponsorship, grants, customer financing or foundation funding documented. Work uses existing local resources. No spending, paid API or infrastructure subscription activated.

## Infrastructure Needs or Requests

Local reference implementation; free public GitHub repository/issues and bounded standard Linux CI only. No paid membership, runner, hosting, model API or infrastructure requested/authorized. No shared source, database, authentication or hosting with IVE or YDTW. Future foundation resources require separate allocation, not presumed by this application.

## Additional Information

New experimental engine-neutral project, no AAIF acceptance/donation announced. Initial implementation is agent-assisted and uses synthetic data only. Proprietary IVE algorithms, calibrations, datasets, private research and unrelated IP are absent. Validation tests declared structure, not economic truth, ownership or entitlement. Newly authored IVP public Apache-2.0 release approved by the owner; public CI and private vulnerability reporting are verified. Legal/signatory and human-maintainer facts still require confirmation before filing. No external adoption, OpenSSF badge, independent audit or paid support claimed.

## Application contact name(s) and email(s)

James Felton Keith — jfk@jamesfeltonkeith.com; founding steward and application contact, Keith Institute. Contact disclosure expressly authorized by the owner.

## Contributing or sponsoring entity signatory information

Contributing organization: Keith Institute. REQUIRED BEFORE SUBMISSION: owner confirmation of exact legal name, business address approved for public disclosure, entity type/jurisdiction, authorized signatory title/authority and rights to newly authored IVP. James Felton Keith is designated application contact; that alone does not verify corporate execution authority. Email: jfk@jamesfeltonkeith.com. No historical third-party address or legal status is asserted as current.

