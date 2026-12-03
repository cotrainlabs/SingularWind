# Decision-envelope freshness guard

## Goal
Implement the first bounded SingularWind primitive: a deterministic, dependency-free guard that explains whether evidence permits an action.

## Scope
Create only singularwind_guard.py and test_singularwind_guard.py. Provide evaluate(envelope, candidate_digest, now) returning a JSON-serializable dict with allowed (bool) and reasons (list of strings). The envelope has candidate_digest (str), expires_at (number), approved (bool), evidence_complete (bool), and effect_status (str). An allowed decision requires an exact nonempty candidate match, an unexpired numeric expiry greater than now, approved exactly True, evidence_complete exactly True, and effect_status exactly "confirmed". Missing, malformed, stale or uncertain input must return allowed False with useful deterministic reasons rather than crash. Reject bool values as numeric times. Preserve input; no I/O, network, time reads, randomness or execution of actions. Validate now as a finite number too. Reject non-finite expiry. Use only Python standard library. Export evaluate from singularwind_guard.py.

Implement as two file-owned packages in dependency order: guard owns singularwind_guard.py; tests owns test_singularwind_guard.py and depends on guard. Tests should import evaluate and use unittest. Do not add packaging, infrastructure, repository configuration, credentials, workflow files, or other source files.

## Exclusions
No LLM integration, workflow engine, database, user interface, authentication system, GitHub integration, merge authority, external dependencies or complete SingularWind application. This feature is an isolated first primitive, not the full project charter.

## Acceptance criteria
- A complete, approved, current, unexpired envelope with confirmed effect returns allowed True and an empty reasons list.
- A mismatched or missing candidate, absent approval, incomplete evidence, expired or invalid time, or uncertain effect returns allowed False and explanatory reasons.
- Missing fields, non-dict envelopes, booleans used as numbers and non-finite numeric times fail closed without exceptions.
- Results are deterministic and JSON serializable, and the input object remains unchanged.
- python3 -m unittest -v test_singularwind_guard passes with independent tests covering the successful case and each failure category.
