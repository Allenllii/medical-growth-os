# Workflow: platform-build

## Goal

Deliver a working internal Medical Growth OS before general SaaS expansion.

## Steps and artifacts

1. **discovery** → `product/discovery.json`: users, jobs, constraints, current tools, volumes, approvals, data classes.
2. **prd** → `product/prd.md`: scope, non-goals, journeys, functional requirements, NFRs, acceptance criteria.
3. **architecture** → `engineering/architecture.md`: context, containers, components, data boundaries, queues, search, audit, failure modes.
4. **data_model** → `engineering/schema.sql` and `engineering/entity-contracts.json`.
5. **api_contract** → `engineering/openapi.yaml`: versioned APIs, auth, idempotency, errors, pagination.
6. **workflow_engine** → application code for state transitions, gates, retries, receipts, and audit logs.
7. **integration_adapters** → GitHub/knowledge/CRM/analytics/storage/communications adapters selected from the integration matrix.
8. **frontend** → command center, topic/evidence, expert, content, compliance, analytics, and opportunity views.
9. **security** → data classification, RBAC, secret handling, retention, audit, backup and recovery.
10. **tests** → unit, contract, migration, workflow, permission, integration, and E2E suites.
11. **observability** → logs, traces, errors, model cost, human minutes, queue and workflow health.
12. **release** → CI, deployment, migration receipt, smoke test, rollback and runbook.

## Default reference architecture

- Web: Next.js/React or existing repository stack.
- API: typed service layer; keep provider adapters behind interfaces.
- Database: PostgreSQL with migrations and append-only audit events.
- Search: PostgreSQL full-text first; vector retrieval only for a measured use case.
- Workflow: explicit state machine before adopting a heavy orchestration product.
- Files: object storage with content-addressed hashes.
- Auth: organization-aware RBAC; no patient data in MVP.
- LLM: provider gateway with prompt/version/model/cost logs.

Adapt to an existing codebase. Do not replace working infrastructure without evidence.

## Mandatory engineering gates

- PRD acceptance criteria exist before feature implementation.
- Migration can apply and roll back on an isolated database.
- External writes are idempotent and store destination receipts.
- Human approval is server-enforced, not only displayed in UI.
- Claims and approvals bind to immutable version hashes.
- CI and the critical E2E journey pass before release.
