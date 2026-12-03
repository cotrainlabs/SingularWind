# P01: Architecture, ownership boundaries and release gates

# SingularWind initial work plan: architecture and release gates

## Goal
Begin the first release of SingularWind, a decision-assurance Python SDK and scoped MCP capability backed by CausGraph. This request starts only P01: record the architecture, ownership boundaries, decision register and release gates before implementation contracts are frozen.

## Scope
Write only `docs/ARCHITECTURE.md`, `docs/DECISIONS.md` and `docs/RELEASE_GATES.md`. Organize them into small disjoint file-owned packages, at most two running concurrently, with dependencies where the decision register and gates require the architecture. Use existing repository contents as evidence; do not remove the qualification history or guard example.

SingularWind's intended first-release capabilities are versioned decision envelopes; evidence hashes/provenance/freshness; explicit dependency relationships; selective revalidation with conservative handling of unknown equivalence; bounded deterministic failure rehearsals; execution-time candidate/approval checks; uncertain-effect reconciliation; a Python SDK; scoped MCP integration; explanations and inspectable history. Coding-agent decisions are the initial domain, not a universal safety guarantee.

CausGraph owns durable decisions, workflow state, prerequisites, assignments, execution records, budgets, accepted evidence and causal history using its server interfaces and RocksDB. SingularWind supplies envelope contracts, dependency interpretation, rehearsal scenarios, reassessment logic and agent-facing integration. Private content-addressed artifacts hold large snapshots, patches and logs. Do not add SQLite/Firestore or an in-memory coordinator as a parallel authority. Reuse CausGraph primitives; raise narrowly scoped prerequisite questions for missing atomic capabilities.

Models propose untrusted evidence and explanations. They cannot grant permissions, approve their own work, change contribution policy or authorize merge. Restricted adapters execute only current, explicitly authorized effects. GitHub is authoritative for repository contents, checks, reviews, branch protection and merge state. Fresh executions must use exact candidate/policy-bound context and verified baseline evidence rather than assumed conversational memory.

Record unresolved choices honestly: license, final SDK contracts, actual CG MCP catalog/capabilities, approved deployments, credentials, numeric budgets and release-owner approvals. This request does not settle them. The configured pipeline's phase/contribution limits and separate human gates remain in force. No credentials or secret values belong in these documents.

After P01 is reviewed and accepted, P02 freezes envelope/evidence/dependency/result contracts; P03 adds minimal packaging/offline checks; P04 independently specifies at least 20 acceptance scenarios. Later batches implement parsing, evidence/dependency validation, selective revalidation, CG integration, bounded rehearsal, execution guards, conditional adapters, reconciliation, context, optional model advice, SDK/MCP, history, comparison benchmarks and release evidence. List those as deferred dependencies, not completed or automatically authorized work. The full release is developed through subsequent reviewed batches.

## Exclusions
No application implementation, new dependencies, packaging, schemas, CI workflow changes, infrastructure, IAM, billing, credential changes, deployment, domain setup, release publication or automatic dispatch of later packages. No training a model, formal-verification claims, universal risk prediction or replacement IDE. Do not copy or recreate the coding-pipeline infrastructure inside SingularWind.

## Acceptance criteria
- ARCHITECTURE explains decision assurance, the CG/SingularWind/model/adapter/GitHub boundaries, RocksDB authority and immutable artifact handling without a second mutable task ledger.
- DECISIONS distinguishes owner decisions, assumptions and unresolved questions. It does not invent approvals, license choices, server capabilities, tool names or credentials.
- RELEASE_GATES defines scope/contracts, deterministic authority, integration, bounded live qualification and release-owner gates. Include candidate changes, revoked/expired approvals, missing context, duplicates/reordering, concurrency, worker crashes and lost acknowledgements as required negative scenarios.
- At least 20 deterministic scenarios and an independent held-out subset are required before release. Baseline comparisons must already check candidate and approval freshness. State latency/repeated-work/model-cost/compatibility evidence requirements and limitations; do not claim tests or benefits already demonstrated.
- All three documents are substantive Markdown, each at least 200 characters; the approved offline file check passes. Independent semantic review and explicit human publication/merge approvals remain mandatory. Passing a file-presence check alone does not accept the design or authorize later packages.

