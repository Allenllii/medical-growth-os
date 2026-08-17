# Anti-patterns and recovery

## Do not

- Start building dashboards before defining states and entities.
- Treat every function as an autonomous Agent.
- Use one composite score as proof of medical truth or revenue causality.
- Generate medical claims first and “run compliance at the end”.
- Auto-contact experts, auto-publish, or auto-approve proposals.
- Let derivative content drift from the approved Evidence Cards.
- Restart a large batch from zero when a valid checkpoint exists.
- Trust a partial artifact after an unexpected interruption.
- Retry with the same prompt and no issue list.
- mark an empty category complete without an explicit checked-empty record.

## Retry policy

Attempt 1: normal generation and independent check.

Attempt 2: regenerate with exact `previous_issues`, affected IDs, and invariant fields.

Attempt 3: reset the paired upstream generator and checker; reduce the batch or scope.

After 3 failures: set `blocked`, preserve artifacts and logs, and report the smallest decision needed from the user.

## Paired reset examples

- Evidence validation fails → reset Evidence generation and compliance check.
- Repurposed claim drifts → reset derivative asset and its compliance review, not the approved master.
- Report counts mismatch → regenerate report from source records; do not hand-edit totals.

## Interruption recovery

Resume only with a valid progress file and a structurally valid partial artifact. Without both, quarantine the partial output and rerun the affected step.
