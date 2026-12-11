# P03: Minimal Python packaging and offline checks

## Goal
Implement P03 from the SingularWind first-release work plan: minimal Python packaging and offline checks. Depends on P01 (#12). P03 can proceed independently of P02.

## Scope
- pyproject.toml: minimal installable Python project with src layout and explicit supported Python version/package discovery.
- src/singularwind/__init__.py: minimal package initialization, without future product APIs.
- tests/conftest.py: minimal offline test setup where needed; preserve existing tests.
- tools/check.sh: one offline check entry point for package import and applicable test discovery/execution. Propagate failures with a nonzero exit code.
- README.md: document clean installation and the offline check command, including preparation of test dependencies.

## Acceptance criteria
- A clean local environment can install the package and import singularwind.
- Packaging uses src layout without exposing unrelated support directories as packages.
- The documented offline check command checks import and discovers/runs applicable tests; failures return nonzero. Record the discovered test count; do not silently skip expected tests.
- Checks require no credentials, CausGraph services, inference or cloud/network calls. Dependency installation is a separate preparation step.
- Existing tests and features are preserved.
- Independent review verifies this scope; record actual commands, results and exact tested revision.

## Exclusions
No CI/.github changes, credentials, approval-policy changes, cloud provisioning, deployment, SDK/runtime features or P04-P26 work. Do not modify CausGraph server or demo worker code to complete this task.

## Completion evidence
Provide implementation diff, clean-install/import and offline check results, and independent reviewer disposition. Follow the installed repository policy for plan acceptance and merge; do not invent human approvals. Completion means implemented and verified P03 changes merged to main, not merely a request-document merge.

