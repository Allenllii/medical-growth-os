# Workflow states

## State machine

| Step | Dependency | Artifact | Gate |
|---|---|---|---|
| charter | none | `.medical-growth-os/charter.json` | scope and owner defined |
| schema | charter | `data/schema.json` | entities and required fields valid |
| sources | charter | `research/source_registry.csv` | source tiers and update cadence present |
| topic_backlog | sources | `content/topic_backlog.csv` | scored opportunities with evidence risk separated |
| evidence | topic_backlog | `research/evidence_cards.jsonl` | citations, limits, wording and reviewer status present |
| experts | schema | `crm/experts.csv` | consent/contact state and specialties present |
| interview_pack | evidence, experts | `content/interview_pack.md` | claims and questions trace to evidence |
| master_content | interview_pack | `content/master_content.md` | audience, promise, hook and citations present |
| repurpose | master_content | `content/repurposed_assets.json` | channel-specific assets preserve claims |
| compliance | evidence, repurpose | `reviews/compliance_review.json` | risk tier, issues and human decision present |
| publish_record | compliance | `content/publish_records.csv` | approved version hash and URL/status present |
| performance | publish_record | `analytics/content_performance.csv` | raw metrics and observation window present |
| opportunities | performance | `crm/opportunities.csv` | sourced/assisted/exposed evidence present |
| review_90d | opportunities | `reports/90_day_review.md` | MVP success tests answered with records |

## Status values

`pending`, `dispatching`, `partial`, `completed`, `failed`, `blocked`.

Only the state script may change status. A completed step with a missing artifact is invalid and must be reset.

## Human approval gates

Require explicit human approval for:
- any material medical conclusion;
- R3/R4 compliance risk;
- external expert contact;
- commercial pricing or proposal;
- patient-sensitive data;
- final publication.

## Partial work

For a batch, write `.medical-growth-os/progress/<step>.json` with:

```json
{"cursor":"stable-id","processed":100,"remaining_estimate":240,"artifact":"path","updated_at":"ISO-8601"}
```

Resume only when the progress file exists and the artifact passes structural validation. Otherwise reset the paired generation and checking steps.
