# Queue Qualification Architecture

This document outlines the ownership boundaries between CausGraph, SingularWind, and GitHub within this integration qualification workflow.

## Ownership Boundaries

- **CausGraph**: CausGraph owns durable decisions and approvals across all workflows.
- **SingularWind**: SingularWind supplies decision assurance and verification capabilities.
- **GitHub**: GitHub owns repository state, source trees, and version control integrity.

Together, these three components ensure that decision lifecycle management and repository modifications remain secure, traceable, and bounded.

## Qualification note

Evidence freshness is rechecked before execution.
