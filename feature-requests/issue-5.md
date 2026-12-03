# CausGraph queue qualification B

## Goal
Document the SingularWind decision guard ownership boundary for this integration qualification.
## Scope
Create docs/queue-qualification.md only. Write at least 250 characters of clear Markdown explaining that CausGraph owns durable decisions and approvals, SingularWind supplies decision assurance, and GitHub owns repository state. Include a section headed Qualification note with the exact sentence: Evidence freshness is rechecked before execution.
## Exclusions
No application code, dependencies, CI, configuration, secrets, billing or infrastructure changes. Preserve all other repository contents.
## Acceptance criteria
- The document is at least 250 characters and clearly states the three ownership boundaries.
- The qualification note includes the requested exact sentence and contains no merge-conflict markers.

