# Queue Qualification: SingularWind Decision Guard

This document outlines the core architecture and ownership boundaries for the SingularWind decision guard integration qualification.

## Ownership Boundaries

The system responsibilities are partitioned into three distinct ownership domains:
- **CausGraph** owns durable decisions and approvals across all development lifecycles.
- **SingularWind** supplies decision assurance to validate and safeguard operational flows.
- **GitHub** owns repository state, canonical references, and hosted assets.

## Qualification note

Approval checks are candidate-bound.
Evidence freshness is rechecked before execution.
