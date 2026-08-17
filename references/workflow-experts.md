# Workflows: expert-crm and interview-production

## Expert CRM

1. Define specialty/topic scope.
2. Collect only permitted professional/public information.
3. Normalize institution, specialty, research topics, public sources, relationship owner and stage.
4. Deduplicate by stable identifiers and manual review.
5. Rank fit with an explainable match record.
6. Draft outreach; a human approves and sends through Gmail/Outlook or another connected channel.
7. Store external message/thread receipts, not copied secrets.

Stages: `identified → researched → approved_for_contact → contacted → replied → meeting → collaborated → active`.

## Interview production

1. Build expert brief and conflicts/disclosures.
2. Attach topic background and Evidence Card IDs.
3. Produce 10 core questions, 10 follow-ups, controversy, patient, international and industry questions.
4. Mark prohibited claims and escalation points.
5. Create recording/capture plan and consent state.
6. After interview, produce transcript reference, quote approvals, evidence updates and content handoff.

## Outputs

- `crm/experts.csv`
- `crm/expert_matches.json`
- `interviews/<id>/expert_brief.md`
- `interviews/<id>/interview_pack.md`
- `interviews/<id>/handoff.json`
