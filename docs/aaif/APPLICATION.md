# AAIF Sandbox application — submitted

Public application: https://github.com/aaif/project-proposals/issues/85. Owner-confirmed entity, signatory and ongoing human-maintainer details recorded December 21, 2026. Public source, Apache-2.0 license, release and CI verified. This is an application, not foundation acceptance or an executed legal agreement.

## Project Name

Informational Value Protocol (IVP)

## Project Description

IVP is a new experimental interchange protocol for human/agent informational contributions, artifact lineage and economic assertions. Version0.1.0a1 implements closed JSON schemas, a Python SDK, local SQLite revision storage, a stdio MCP binding and a synthetic three-process agent demo. It preserves distinctions between reported anchors, estimates, proposed participation and actual compensation. It neither values contributions nor establishes ownership or entitlements. Initiated at James Felton Keith’s request in December2026, informed by general informational-economics research and public financial-intelligence concepts. Newly authored, with no imported private IVE implementation or datasets. No prior adoption history is claimed.

## Preferred Lifecycle Stage

Sandbox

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

Public GitHub Actions runs on main pushes, pull requests and manual dispatch: pinned official action SHAs, Linux/Python3.11 and3.12, read-only token, no secrets/deployment, ten-minute job timeouts and seven-day artifacts. Both jobs pass the 75-test suite, deterministic three-process fixture comparison, independent stdio MCP tool smoke test, static release checks and wheel/sdist build. Verified run: https://github.com/InclusionScore/informational-value-protocol/actions/runs/50841406951. Local fresh-wheel CLI/MCP smoke tests also pass. Releases use annotated experimental tags with wheel/sdist/checksums; no PyPI upload or automatic deployment. https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/RELEASE.md Published experimental release: https://github.com/InclusionScore/informational-value-protocol/releases/tag/v0.1.0a1; CI-built wheel/sdist and SHA256SUMS are attached.

## Public-Facing Contribution Process for Specifications

Issues and pull requests, Apache-2.0 contribution terms, own DCO 1.1 sign-off, AI-assistance disclosure, reproducible tests, seven-day normative discussion and versioned breaking changes. Maintainers record single-maintainer review exceptions. No external contributions claimed. https://github.com/InclusionScore/informational-value-protocol/blob/main/CONTRIBUTING.md

## Publicly Accessible Issue Tracker

https://github.com/InclusionScore/informational-value-protocol/issues

## External Project Dependencies

Runtime: Python standard library (PSF license), jsonschema4.25.1 (MIT), attrs (MIT), jsonschema-specifications (MIT), referencing (MIT), rpds-py (MIT), typing_extensions (PSF-2.0). Exact installed versions and metadata are in dependency-inventory.json and requirements-runtime.lock. Build-only tools are separately pinned in requirements-dev.lock. MCP wire binding is newly written; no official MCP SDK is bundled. No commercial IVE, YDTW database, hosted service, paid API or private dataset dependency.

## Maintainers & Contributors

Founding human maintainer and steward: James Felton Keith, Keith Institute; GitHub administrative identity @InclusionScore; contact JFK@JamesFeltonKeith.com. He explicitly confirmed ongoing human maintainership on December 21, 2026, with responsibility for technical maintenance, security-report triage, testing, documentation, contribution/release review and AAIF responses. Codex assists under his human oversight. Initial implementation and commits are agent-assisted under his direction; this is not independent adoption or external human review. Documented intent to grow contributors through public issues/PRs, conformance cases and the committer process. No additional maintainers, unaffiliated contributors or TC sponsor claimed. https://github.com/InclusionScore/informational-value-protocol/blob/main/MAINTAINERS.md; https://github.com/InclusionScore/informational-value-protocol/commits/main

## Leadership Team & Decision Process

James Felton Keith is the founding steward, ongoing human maintainer, application contact and owner-confirmed authorized signatory for Keith Institute. Technical changes follow public issues/PRs and documented rationale; the steward retains human oversight and legal, expenditure, appointment/access and material licensing decisions. Codex supports the work without independent governance authority. No TSC or independent committee is claimed. Entity details and signing authority are attested by the authorized signatory for application intake; execution-ready legal verification remains with LF Legal.

## Lifecycle Stage Evidence

https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/THESIS.md provides the Sandbox pre-adoption case, intended users and Growth criteria; https://github.com/InclusionScore/informational-value-protocol/blob/main/ROADMAP.md sets 6–12-month milestones. A public Apache-2.0 working implementation and experimental release exist; all 75 tests, deterministic demo, MCP smoke tests and packaging checks pass on Linux/Python3.11 and3.12 (https://github.com/InclusionScore/informational-value-protocol/actions/runs/50841406951). James Felton Keith explicitly commits to ongoing human maintainership and growing the contributor base. The authorized signatory approves IVP-only asset transfer upon acceptance and LF charter adoption in principle. No unaffiliated production adoption or Growth-stage multi-organization history is claimed. TC/GB votes, execution of contribution/charter agreements and onboarding remain foundation admission steps after intake.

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

New experimental engine-neutral project; no AAIF acceptance, donation, sponsorship or independent audit announced. The implementation is agent-assisted under the confirmed human maintainer and uses synthetic data only. No proprietary IVE algorithms, calibration, private research, datasets, credentials, preexisting Keith Institute IP or InclusionScore assets are included. Structural validation is not economic truth, ownership or entitlement. Public release, permissive license, public CI, contribution workflow and private vulnerability reporting are verified. Current entity/signatory facts are supplied and confirmed by James Felton Keith for this application; no independent incorporation, tax-status, trademark-clearance or legal-opinion certification is asserted. Historical similarly named charity listings are not used to infer this contributing corporation’s tax status or authority. Final LF agreements and exact IVP-only asset schedule remain subject to LF Legal review. Additional recurring cost is $0; no paid service or membership requested.

## Application contact name(s) and email(s)

James Felton Keith — JFK@JamesFeltonKeith.com. Founding steward, founding and ongoing human maintainer, and application contact for Keith Institute. Public disclosure authorized by the owner.

## Contributing or sponsoring entity signatory information

If an organization:

| Name | Address | Type (e.g., Delaware corporation) | Signatory name and title | Email address |
|---|---|---|---|---|
| Keith Institute | 650 Lenox Ave, STE 5K, New York, NY 10037, USA | Michigan corporation (C-Corp), United States | James Felton Keith — Authorized signatory; Founding steward and human maintainer | JFK@JamesFeltonKeith.com |

Exact entity name, type/jurisdiction, business address, authorized signatory and contact above were explicitly supplied and confirmed by James Felton Keith for this public application. No unprovided officer title, registration number or tax identifier is inferred. The owner authorizes Apache-2.0 for newly authored IVP and confirms continuing IVP-specific contribution authorization. No contribution agreement has been executed; LF Legal verifies final authority, documents and asset schedule before execution. This application does not sign any agreement on his behalf.

