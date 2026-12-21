# IVP 0.1 — protocol specification

Status: experimental release candidate. Normative MUST/SHOULD/MAY describe conformance to this local draft only. No external standards approval is claimed.

## 1. Scope and separation

IVP defines payload semantics and a local MCP binding for exchanging informational contribution records. Valuation, calibration, compensation allocation, legal rights and settlement algorithms are outside the protocol. A sender MAY use any independent economic engine. An implementation MUST NOT require IVE or any commercial product to validate or trace a bundle.

## 2. Envelope and identifiers

A bundle MUST contain `protocol_version: "0.1"`, UUID-URN `id`, RFC3339 `created_at`, and arrays `actors`, `artifacts`, `contributions`, `assertions`. Optional `supersedes` identifies an earlier external bundle. All IDs MUST be canonical lowercase version-4 UUID URNs and unique across the envelope and all record types. IDs are opaque and MUST NOT be derived from names, email addresses or low-entropy personal identifiers. Fresh context-local identifiers SHOULD be used when cross-context linkage is unnecessary. IVP does not authenticate their holder.

Core objects are closed: unrecognized fields MUST be rejected. Future fields require a versioned schema change; 0.1 has no arbitrary extensions bag. Unknown protocol versions MUST be rejected. An implementation MAY transport externally authenticated IVP records but MUST NOT claim that IVP 0.1 itself verifies identity or signatures.

## 3. Actors, artifacts and contributions

An actor declares kind `human`, `agent` or `organization`, a bounded label and privacy mode `public`, `contextual-pseudonym` or `withheld`. Withheld mode SHOULD use a nonspecific label. The mode is a disclosure declaration, not a technical anonymity guarantee.

An artifact records a label, optional HTTPS/URN locator, and zero or more `derived_from` artifact IDs within the bundle. Locators MUST be treated as untrusted data and MUST NOT be fetched automatically by the reference tools. Artifact edges MUST form an acyclic graph. Imported evidence is an artifact reference; no raw contribution text is required.

A contribution links one actor to one artifact with role `authored`, `curated`, `transformed`, `reviewed` or `provided-context`, a recording timestamp, artifact evidence references and a rights-status declaration. Every actor, artifact and evidence reference MUST resolve within the bundle. Rights status can be unknown, permission-asserted, public-license-asserted or restricted. A recording MUST NOT be interpreted as proof of authorship, permission, ownership or causation. Historical omissions are possible.

## 4. Economic assertion interface

Each assertion MUST identify its issuer, target artifact/contribution, category, epistemic status, amount, currency, financial basis, exact scope, period, engine identifier/version, evidence, dependencies, assumptions and qualification. Engine identity/version are declared metadata; a method reference is optional. Private engine implementations and calibration data MUST remain outside the bundle unless separately authorized for disclosure. A consumer MUST NOT require a proprietary formula to read a record.

Categories are reported-financial-anchor, attributable-value, proposed-participation, actual-compensation and remaining-gap. Status is reported, estimated, hypothetical or unknown. `unknown` MUST use JSON null for amount; null MUST NOT be coerced to zero. Monetary amounts MUST be fixed-point decimal strings (up to20 integer and8 fractional digits), never binary JSON numbers or exponent notation. Currency is a three-uppercase-letter code; 0.1 validates syntax only, not a currency registry. Amounts may be signed, including losses/revisions. Consumers MUST interpret sign with the stated basis, not infer a universal policy.

Financial basis distinguishes gross-revenue, net-income, net-surplus, asset-stock, transaction-value, contract-total, cost-savings and payment. An asset stock MUST have an `as_of` date. Other bases MUST have inclusive `start` and `end` dates with start no later than end. A multi-year contract MUST NOT be relabeled annual income; overlapping measures MUST NOT be added merely because they share a currency.

A reported assertion MUST cite at least one artifact, but citation does not establish truth. Actual compensation MAY be reported or unknown; it MUST NOT be hypothetical. Explicitly reported zero requires evidence and remains a claim to verify. Proposed participation MAY be hypothetical or unknown; it MUST NOT be represented as an observed payment or legal entitlement.

A non-null remaining-gap assertion MUST depend on at least one reported actual-compensation assertion whose target, currency, scope and period match. Unknown matched payments prohibit a numeric gap. IVP validates these dependencies, not the gap formula or completeness of compensation evidence. Assertion dependencies MUST be acyclic and internal. A consumer SHOULD independently verify financial sources, methods and evidence before relying on an assertion.

## 5. Comparison and contestability

The SDK compares target, category, status, currency, basis, scope and period. A mismatch is returned explicitly; no ranking, arithmetic aggregation or winning engine is chosen. Matching metadata does not prove matching methodologies or financial comparability. Alternative assertions coexist; correction uses a new bundle and explicit supersedes link. The reference store rejects different content under an existing ID and accepts identical replay. Old versions remain locally retrievable. This is application-level revision control, not a cryptographically secured or globally ordered log.

## 6. Encoding and bounded processing

Wire documents MUST be UTF-8 JSON without duplicate keys, NaN or Infinity. The reference profile limits a message/bundle to262144 bytes, JSON nesting to24, inspected nodes to20000, actors to100, each other record array to500, parents/evidence/dependencies to50 and lineage/dependency depth to128. JSON Schema imposes field lengths and counts. Receivers MUST reject invalid input, not silently truncate records. Ordered arrays preserve sender order; sorted serialization is reproducible for this Python implementation, not a cross-language canonicalization or signing standard.

## 7. Bindings and errors

The CLI and Python SDK use the same schema and semantic validator. `ProtocolError` indicates invalid shape, references, semantics or limits. MCP uses newline-delimited JSON-RPC2.0 stdio and the2025-11-25 lifecycle. Tools are `ivp_validate`, `ivp_trace`, `ivp_compare`. Capabilities, initialization, error behavior and exact invocation examples are in docs/MCP.md. The reference service has no HTTP listener, filesystem-read tool, URL-fetch tool or economic engine executor.

## 8. Privacy and trust

Implementers MUST minimize identifiers and source contents, respect access/retention restrictions, and never treat rights assertions as consent. A deployment SHOULD obtain a lawful basis, keep identity mappings in a separately protected system if needed, apply its own access controls and redact data before disclosure. IVP cannot infer whether an export contains personal or commercially sensitive information. Validators MUST NOT execute text in labels, assumptions or source documents. Such fields can contain prompt injection and remain untrusted data.

## 9. Versioning and conformance

Breaking field/semantic changes require a new protocol version. SDK package versions follow pre-release semantic versioning independently. A conforming0.1 consumer rejects invalid shape/reference/accounting-state cases in the test suite and preserves all valid fields and nulls on round trip. Passing these tests is self-tested compatibility only. Interoperability with an independent implementation, authentication profiles and standard signature bindings remain roadmap work.
