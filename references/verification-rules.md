# Verification and recovery

## Deterministic order

1. artifact exists at declared path;
2. syntax/schema pass;
3. required values are non-empty and enums/types valid;
4. IDs are unique and references resolve;
5. upstream hashes match state;
6. human-gate record binds to exact artifact hash;
7. external write has a provider receipt;
8. counts/reports derive from source records;
9. workflow acceptance test passes.

## Severity

- CRITICAL: privacy leak, unsupported medical conclusion, approval bypass, destructive state corruption.
- MAJOR: missing artifact/field/reference, invalid transition, claim drift, failed integration write.
- MINOR: non-blocking wording/format/optional metadata.

## Recovery

- Retry with structured previous issues, never the same unmodified prompt.
- Reset the failed producer/checker pair and all hash-dependent downstream steps.
- Resume a batch only with a valid progress file and structurally valid partial artifact.
- After three failures, mark only the workflow blocked and preserve logs/artifacts.
- Do not claim completion from an assistant summary; state and validators decide.
