# Workflows: topic-intelligence and evidence-research

## Topic intelligence

1. Register authoritative sources with type, jurisdiction, authority tier, update cadence and retrieval date.
2. Collect candidate signals in bounded batches with stable cursors.
3. Normalize and deduplicate topics.
4. Score separately: viral potential, authority, global angle, expert access, B2B relevance, evidence readiness, risk.
5. Produce a prioritized backlog with an explicit reason and expiry/review date.

## Evidence research

1. Decompose the topic into falsifiable claims.
2. Search primary/authoritative sources before commentary.
3. Record PICO/PECO fields, jurisdiction, publication date, effect, limits, citation and access date.
4. Draft permitted and prohibited wording.
5. Map each public claim to Evidence Card IDs.
6. Route medical conclusions to a named reviewer.

## Source/tool order

Use native web search for discovery; use Zotero/knowledge MCP when connected for library retrieval; use official regulators, trial registries, guidelines and papers for final support. Do not use social posts or company marketing as sole support for material medical claims.

## Outputs

- `research/source_registry.csv`
- `research/topic_backlog.csv`
- `research/evidence_cards.jsonl`
- `research/claim_evidence_map.csv`
