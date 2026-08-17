# Verification rules

## Severity

- `CRITICAL`: privacy breach, unsupported medical conclusion, missing mandatory human approval, destructive state corruption. Stop immediately.
- `MAJOR`: missing required artifact/field, broken evidence link, invalid status transition, claim drift. Reset paired generation/check step.
- `MINOR`: wording, formatting, or optional metadata issue. Permit limited progress only when recorded.

## Deterministic checks first

For every declared artifact verify:
1. file exists and is non-empty;
2. extension and syntax are valid;
3. required fields/sections are present;
4. IDs are unique and references resolve;
5. required approval fields exist for the risk tier;
6. state and artifact hashes agree;
7. counts in reports match source records.

Run `validate_artifact.py` before judgmental review.

## Judgmental checks second

Use a separate checker role for:
- strategic fit and audience clarity;
- evidence applicability and limitation handling;
- interview quality;
- content coherence and platform fit;
- compliance ambiguity;
- commercial usefulness without editorial compromise.

The checker returns issues only. It must not repair the target in the same pass.

## Completion

A step passes only when deterministic checks pass and required judgmental/human gates are recorded. Final 90-day review must cite actual project files and raw metrics.
