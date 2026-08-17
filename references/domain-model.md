# Domain model

Core entities: `Source`, `Topic`, `Claim`, `Evidence`, `Expert`, `Interview`, `Content`, `ContentVersion`, `Approval`, `Publication`, `MetricObservation`, `LearningDecision`, `Company`, `Interaction`, `Opportunity`, `Proposal`, `IntegrationReceipt`, `AuditEvent`.

## Required invariants

- IDs are stable, unique and provider-independent.
- External IDs are stored in an adapter mapping table.
- Every material Claim resolves to Evidence.
- Every derivative resolves to an approved ContentVersion hash.
- Every high-risk Approval resolves to approver, decision, time and artifact hash.
- Every external write resolves to an IntegrationReceipt.
- Every opportunity influence label resolves to one or more Interactions.
- Audit events are append-only.

## Data classes

`PUBLIC`, `BUSINESS_CONFIDENTIAL`, `EXPERT_PRIVATE`, `PATIENT_SENSITIVE`.

Patient-sensitive data is outside the MVP. Stop ingestion and route to an approved clinical/privacy system.
