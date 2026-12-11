# P02: Freeze versioned envelope, evidence, dependency and result contracts: schemas/, docs/CONTRACTS.md

## Goal

Establish the reviewed v1 record contracts for SingularWind before implementing parsing, evidence validation, dependency traversal or CausGraph integration.

Depends on acceptance of P01 (#12). Existing drafts and offline check results are starting evidence; they do not constitute contract approval.

## Scope

Review and finalize:

- schemas/records-v1.schema.json
- docs/CONTRACTS.md
- tests/contracts/fixtures/
- tests/contracts/test_schemas.py
- tests/contracts/requirements.txt
- docs/CONTRACT_CHECK_RESULTS.md

Cover all five existing record types: envelope, evidence, dependency, change and assessment. Assessment is the current decision-result representation; document its limits clearly.

Define:

- Required fields, strict unknown-field rejection, supported versions and version-change policy.
- Exact action, target, expected target version, repository, candidate/base, policy, charter and epoch bindings.
- Evidence provenance claims, subject and artifact digests, observation times, expiry and immutable artifact references.
- Dependency references, pinned digests and conservative handling of unknown dependencies or equivalence.
- Change observations and assessment dispositions, reasons, evidence coverage and owner revision.
- One explicit canonicalization and digesting specification, including algorithm/version, hashed content, timestamp and number rules, with deterministic test vectors.
- Structural constraints versus semantic checks deferred to P05–P11, with an owner for each deferred check.

Logical product bindings must remain distinct from native CausGraph InstanceScope and authenticated identity. Do not invent endpoints, MCP tools or unsupported atomic guarantees.

## Acceptance criteria

- [ ] Contracts and documentation agree on every record type, required field, version and bound.
- [ ] Valid fixtures cover all five record types.
- [ ] Negative fixtures cover missing required bindings, malformed digests, unsupported versions, unknown fields at top and nested levels, invalid timestamps, duplicate references and collection/artifact limits.
- [ ] Canonicalization test vectors establish stable digests and distinguish candidate, envelope and artifact identity.
- [ ] Documentation specifies UTC/time handling, expiry ordering and freshness requirements; runtime checks are clearly distinguished from schema validation.
- [ ] Well-formed but semantically unsafe examples document expected later rejection or hold: mismatched bindings, stale/revoked approval, unverified provenance, unresolved references and partial/unknown coverage.
- [ ] An approval evidence category or producer name never establishes authenticated approval. eligible_at_observation never grants reusable execution permission.
- [ ] Unknown equivalence broadens reassessment; protected effects require current authority and sufficient verified evidence.
- [ ] The documented offline command passes without credentials, CG services, inference or cloud calls:

  python -m unittest discover -s tests/contracts -v
- [ ] Check results record the exact command, validator version, outcomes and untested semantics.
- [ ] Independent semantic review and applicable human contract approval are recorded before v1 is marked frozen. Unresolved contract-defining choices block the freeze.

## Exclusions

No SDK/runtime implementation, packaging, CI workflow changes, live CG/MCP integration, new authority store, cloud resources, credentials, IAM, paid calls, deployment, publication or merge.

P04 owns the independent acceptance-case specification. P05–P11 own runtime validation and authority integration. Structural fixture success alone does not satisfy those packages or release gates.

## Completion evidence

Provide the reviewed contract diff, fixture coverage, offline results, unresolved questions and reviewer disposition. Record the exact reviewed revision and contract version when accepted.
