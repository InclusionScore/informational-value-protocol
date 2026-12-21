# AAIF project proposal — owner-review draft, NOT SUBMITTED

All27 official form fields are addressed below. Unverified legal details and unmet readiness gates are explicitly unresolved, not filled with invented information. Required transfer checkbox remains unchecked. Template blob dad215d9ddf2ecc41a5480edd89b9ac063eeb9df.

## Project Name

Informational Value Protocol (IVP)

## Project Description

IVP is a new experimental interchange protocol for human/agent informational contributions, artifact lineage and economic assertions. Version0.1.0a1 implements closed JSON schemas, a Python SDK, local SQLite revision storage, a stdio MCP binding and a synthetic three-process agent demo. It preserves distinctions between reported anchors, estimates, proposed participation and actual compensation. It neither values contributions nor establishes ownership or entitlements. Initiated at James Felton Keith’s request in December2026, informed by general informational-economics research and public financial-intelligence concepts. Newly authored, with no imported private IVE implementation or datasets. No prior adoption history is claimed.

## Preferred Lifecycle Stage

Sandbox — intended target after public release, permissive-license activation and outstanding owner/legal/maintainer decisions. IVP is not currently admitted or ready to represent those gates as met.

## Alignment with AAIF Mission

IVP aims to improve interoperable accounting and traceability across agent workflows. Human and agent records share an engine-neutral schema; competing economic assertions remain distinct and contestable. A private valuation vendor can supply an assertion without controlling the protocol or disclosing its algorithms. Neutral governance is proposed; external community validation and adoption remain future work.

## Relation to Existing AAIF Projects

Implemented: tools-only MCP2025-11-25 stdio binding using initialization, ping, tools/list and tools/call; tested with a local independent stdlib wire client. Potential consumers include MCP-compatible agents; no goose, AGENTS.md execution integration or external host certification is claimed. The protocol is a payload layer, not a replacement transport or agent framework. CAX and sources-lib submissions were reviewed as adjacent interoperability proposals; no collaboration, acceptance status or endorsement is inferred. A2A, W3C PROV/OpenLineage mappings and independent implementations are planned, not implemented.

## Example Use Cases and Evidence of Adoption

Implemented demonstration: synthetic human context passes through collector, analyst and reviewer in three separate deterministic Python processes. Trace reaches the human input and all agent outputs. Two mock engine assertions coexist and are compared without ranking; compensation stays null. Reproduce with python demo/run.py and python demo/mcp_client.py. These are local fixtures, not LLM inference, real valuations, customer pilots or production adoption. Intended users: agent integrators, provenance systems, creator/worker representatives and independent economic analysts. No documented external interest or unaffiliated production adopters yet. See https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/THESIS.md.

## Technical Committee Sponsor (if identified)

None identified or contacted. No sponsor endorsement or mentorship commitment claimed.

## GitHub Repository URL

https://github.com/InclusionScore/informational-value-protocol — private preparation repository; public access is pending explicit owner publication approval.

## License

Apache License2.0 is proposed in LICENSE.proposed, not activated. The preparation copy is not yet an OSI-permissively released project. Root LICENSE states this restriction. Owner rights confirmation and public licensing approval are outstanding; proprietary IVE material is excluded.

## Governance Model

Preparation-stage owner stewardship with a proposed transparent maintainer/RFC process. Normative changes require discussion, compatibility/security analysis and recorded rationale; additional independent reviewers/committers are sought. Single-maintainer limitations are explicit. No existing multi-organization governing body. https://github.com/InclusionScore/informational-value-protocol/blob/main/GOVERNANCE.md. LF charter/IP terms and IVP-specific asset transfer require owner/legal approval; no agreement executed.

## CI/CD & Release Workflow

Implemented: local unittest suite, reproducible demo, MCP subprocess wire smoke test, offline secret/import/proposal checks, dependency inventory and Python wheel/sdist build. Proposed GitHub Actions workflow template is inactive, so no public CI run or remote release automation is claimed. Releases are owner-reviewed pre-release tags and built artifacts; no package registry publication or deployment yet. Planned: public Linux/Python matrix checks and independent host tests after approval. See https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/RELEASE.md.

## Public-Facing Contribution Process for Specifications

CONTRIBUTING.md describes issues, pull requests, seven-day normative discussion, versioned breaking changes and proposed DCO sign-off. It is currently a private preparation process; public participation cannot occur until the repository/license gates are resolved. https://github.com/InclusionScore/informational-value-protocol/blob/main/CONTRIBUTING.md. No public external contributions claimed.

## Publicly Accessible Issue Tracker

https://github.com/InclusionScore/informational-value-protocol/issues — exists with the private repository but is not publicly accessible yet. Public visibility is an unmet admission requirement pending owner approval.

## External Project Dependencies

Runtime: Python standard library (PSF license), jsonschema4.25.1 (MIT), attrs (MIT), jsonschema-specifications (MIT), referencing (MIT), rpds-py (MIT), typing_extensions (PSF-2.0). Exact installed versions and metadata are in dependency-inventory.json and requirements-runtime.lock. Build-only tools are separately pinned in requirements-dev.lock. MCP wire binding is newly written; no official MCP SDK is bundled. No commercial IVE, YDTW database, hosted service, paid API or private dataset dependency.

## Maintainers & Contributors

Proposed owner/steward: James Felton Keith, Keith Institute affiliation supplied by owner. Hosting account: @InclusionScore. Initial implementation is agent-assisted work prepared for owner review; commit history is at https://github.com/InclusionScore/informational-value-protocol/commits/main. No independent contributors or active human maintainer commitment are documented yet. Owner must confirm maintenance/security responsibility before claiming this criterion met. See https://github.com/InclusionScore/informational-value-protocol/blob/main/MAINTAINERS.md.

## Leadership Team & Decision Process

James Felton Keith is the proposed owner/steward; legal role requires confirmation. Owner reserves release, licensing, appointments, access, transfer and expenditure decisions. Technical proposals use documented discussion and rationale, with conflict disclosure and independent review sought. No fictitious TSC, appointed reviewers or external organization support. Governance remains provisional pending public community formation and any LF charter.

## Lifecycle Stage Evidence

https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/aaif/THESIS.md provides the Sandbox pre-adoption case and concrete intended users; https://github.com/InclusionScore/informational-value-protocol/blob/main/ROADMAP.md sets12-month milestones. Working local implementation and tests exist. Unmet: public permissive release, public issue/CI access, confirmed actively maintaining human(s), owner-approved LF charter/asset-transfer position and foundation votes/onboarding. No claim to Growth: zero unaffiliated production adopters and no multi-organization six-month contribution history.

## Security

Strict bounded JSON/schema/semantic validation, duplicate-key/non-finite rejection, reference/cycle checks, decimal-string money and null semantics; no automatic URL fetch; no MCP filesystem/shell/network tools; initialization/argument gates; parameterized SQLite,0600 local file permissions and immutable-by-ID application revisions. Tests include malformed inputs and a real stdio subprocess exchange. Local pattern/dependency checks are recorded, not an independent audit, certification or OpenSSF badge. No signatures, authenticated identity, remote authorization, encryption, production multi-tenancy or tamper-proof log. See https://github.com/InclusionScore/informational-value-protocol/blob/main/SECURITY.md and https://github.com/InclusionScore/informational-value-protocol/blob/main/docs/RELEASE_REVIEW.md.

## Website URL

https://github.com/InclusionScore/informational-value-protocol (proposed initial documentation home; private now). No standalone public website deployed. data.jamesfeltonkeith.com is background public research, not IVP hosting or adoption evidence.

## Documented Governance Practices (if any)

https://github.com/InclusionScore/informational-value-protocol/blob/main/GOVERNANCE.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/CONTRIBUTING.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/CODE_OF_CONDUCT.md; https://github.com/InclusionScore/informational-value-protocol/blob/main/MAINTAINERS.md. Documents are implemented as private proposals; open governance in practice and independent maintainership are not established.

## Links to Social Media Accounts

No IVP-specific social accounts exist. Existing personal/publication accounts are not IVP assets and are not offered for transfer.

## Trademark and accounts

- [ ] If the project is accepted, I agree to transfer all project trademarks and accounts to the Linux Foundation under the contribution agreement.

NOT ACCEPTED. Requires explicit owner/legal decision on IVP-specific marks/accounts, technical charter and exact asset schedule. No personal, IVE or YDTW assets are included. Do not submit this mandatory checkbox until the authorized signatory decides.

## Details of Existing Financial Sponsorship

No external financial sponsorship, grants, customer financing or foundation funding documented. Work uses existing local resources. No spending, paid API or infrastructure subscription activated.

## Infrastructure Needs or Requests

Initial release runs locally without hosted services. No paid infrastructure requested. Public repository/issue/CI infrastructure could be considered only after owner approval and within free allowances; no foundation resource commitment presumed. No production hosting/database/authentication shared with IVE or YDTW.

## Additional Information

Private review candidate only; application not submitted and no AAIF acceptance or donation announced. Proprietary algorithms/calibration/private research/data/credentials are excluded. Protocol validation checks declared structure, not economic truth or legal rights. Public naming/trademark clearance, legal entity, rights and maintainers remain unresolved. Roadmap distinguishes implemented local tools from planned independent interoperability/adoption.

## Application contact name(s) and email(s)

Proposed application contact: James Felton Keith — jfk@jamesfeltonkeith.com (business address supplied by owner). Confirm consent to publish contact details before submitting a public issue; no communication has been sent.

## Contributing or sponsoring entity signatory information

NOT PROVIDED / OWNER CONFIRMATION REQUIRED. Keith Institute is the intended project affiliation, but exact legal entity name, registered address, entity type/jurisdiction, authorized signatory name/title and execution email have not been verified. @InclusionScore repository hosting is not proof of legal ownership. If contributing as individuals instead, confirm name, country and email for each rights holder. No signature or transfer authority is presumed.
