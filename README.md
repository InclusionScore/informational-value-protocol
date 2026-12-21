# Informational Value Protocol (IVP)

**0.1.0a1 private release candidate — proposed open-source project, not yet publicly released or licensed.**

IVP exchanges records of human and agent contributions, artifact lineage and economic assertions. Multiple independent valuation engines can supply assertions without publishing their algorithms. IVP records what a party claims; it does not establish causal value, copyright ownership, consent, legal liability or payment entitlement.

This project is independent of the proprietary Informational Value Engine (IVE) and the Your Data, Their Wealth publication. No shared source, database, authentication, hosting, credentials or datasets are required. No private engine integration has been made.

IVP is **not an admitted AAIF project**. An application is prepared for owner review, not submitted. Any future AAIF Sandbox status would not constitute an endorsement.

## Run locally

Python 3.9+; no account, external model or paid API required. Commands from the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.lock
.venv/bin/python -m pip install --no-build-isolation -e .
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python demo/run.py > demo-output.json
.venv/bin/ivp validate examples/seed.json
.venv/bin/ivp put examples/seed.json --database ivp.sqlite
.venv/bin/ivp get urn:uuid:00000000-0000-4000-8000-000000000100 --database ivp.sqlite
.venv/bin/ivp-mcp
```

The demo launches three deterministic local agent processes: collector, analyst and reviewer. It traces all three outputs to a synthetic human contribution. Two static mock engine assertions disagree intentionally. They do not implement valuation methods or demonstrate external adoption, real AI inference or actual compensation.

## Implemented

- Versioned JSON Schema 2020-12 bundle and actor/artifact/contribution/assertion schemas.
- Python SDK: strict validation, context-local UUID identifiers, lineage tracing and scope comparison.
- Immutable-by-ID SQLite reference storage with explicit revisions and idempotent replay.
- MCP 2025-11-25 stdio: initialization, ping, discovery and three bounded tools.
- Offline multi-process demo and automated protocol/security/CLI/MCP tests.

## Read

- [Protocol specification](SPECIFICATION.md) and [SDK guide](docs/SDK.md)
- [Architecture and engine boundary](ARCHITECTURE.md)
- [MCP integration](docs/MCP.md)
- [Privacy](PRIVACY.md), [security](SECURITY.md), [review](docs/RELEASE_REVIEW.md)
- [Governance proposal](GOVERNANCE.md), [contributing](CONTRIBUTING.md), [roadmap](ROADMAP.md)
- [AAIF application draft](docs/aaif/APPLICATION.md), [readiness](docs/aaif/READINESS.md), [Sandbox thesis](docs/aaif/THESIS.md)

## Limitations and decisions

No signatures, authenticated identity resolution, payments, network service, production tenant isolation or independently verified conformance. Local files are controlled by the owner; revisions are not tamper-proof. Pseudonyms and withheld labels do not guarantee anonymity. Evidence URIs are references, never fetched or certified.

Apache-2.0 is proposed in `LICENSE.proposed`; the root `LICENSE` grants no open-source license yet. Owner approval and rights review precede publication. No proprietary IVE material is offered for licensing or donation.
