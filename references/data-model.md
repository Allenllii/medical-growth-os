# Data model

## Core entities

### Topic
`topic_id`, `title`, `domain`, `audience`, `source_ids`, `viral_score`, `authority_score`, `global_angle_score`, `expert_access_score`, `b2b_score`, `risk_score`, `opportunity_score`, `status`, `owner`.

Keep传播潜力 and evidence quality separate. `opportunity_score` is prioritization, not truth.

### Evidence
`evidence_id`, `claim`, `evidence_type`, `population`, `intervention`, `comparator`, `outcome`, `effect_size`, `limitations`, `jurisdiction`, `publication_date`, `last_verified_at`, `citation`, `permitted_wording`, `prohibited_wording`, `reviewer`, `review_status`.

### Expert
`expert_id`, `name`, `institution`, `department`, `specialties`, `research_topics`, `public_profile_url`, `relationship_owner`, `relationship_stage`, `contact_permission`, `last_interaction_at`, `conflicts`, `notes_classification`.

### Content
`content_id`, `topic_id`, `format`, `column`, `channel`, `version`, `status`, `evidence_ids`, `expert_ids`, `risk_tier`, `approval_id`, `published_at`, `url`, `version_hash`.

### Company
`company_id`, `name`, `segment`, `therapeutic_areas`, `products`, `strategic_priorities`, `relationship_owner`, `stage`, `public_sources`, `confidentiality`.

### Interaction
`interaction_id`, `occurred_at`, `type`, `expert_id`, `company_id`, `content_id`, `opportunity_id`, `summary`, `next_step`, `owner`, `evidence_link`.

### Opportunity
`opportunity_id`, `company_id`, `title`, `stage`, `need`, `estimated_value`, `source_type`, `source_content_ids`, `assisting_content_ids`, `evidence_interaction_ids`, `next_step`, `owner`, `status`.

## Attribution

Use only:
- `CONTENT_SOURCED`: content created the first identifiable inbound contact;
- `CONTENT_ASSISTED`: content demonstrably advanced trust, meeting, or stage;
- `CONTENT_EXPOSED`: the account consumed content but influence is unproven.

Preserve raw touchpoints. Never replace them with a synthetic score alone.

## Privacy classes

`PUBLIC`, `BUSINESS_CONFIDENTIAL`, `EXPERT_PRIVATE`, `PATIENT_SENSITIVE`.

Patient-sensitive records are outside the MVP. If encountered, stop ingestion, record only a redacted incident marker, and request an approved handling path.
