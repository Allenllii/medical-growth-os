# Agent contracts

## Dispatch envelope

Give a worker:
- role and bounded objective;
- only necessary references;
- project directory and exact output path;
- selected state slice and input artifact IDs;
- previous issues and retry number;
- maximum batch size and checkpoint interval;
- return contract.

## Return contract

```json
{
  "status": "PASS|FAIL|PARTIAL",
  "step": "step_key",
  "artifact": "absolute-or-project-relative-path",
  "processed_ids": [],
  "cursor": null,
  "issues": [
    {"severity":"CRITICAL|MAJOR|MINOR","location":"id/field/line","message":"specific defect","suggested_reset":"step_key"}
  ],
  "metrics": {},
  "next_recommendation": ""
}
```

## Roles

### Strategist
Defines charter, audience, MVP scope, success tests, owners, and exclusions.

### Intelligence researcher
Builds source registry and topic backlog; separates trend potential from evidence quality.

### Evidence researcher
Creates claim-level Evidence Cards with applicability, dates, limitations, and citations.

### Expert relationship analyst
Builds expert records and recommendations without initiating contact.

### Interview director
Produces the interview pack from approved evidence and expert context.

### Content producer
Creates master and derivative assets without changing evidentiary meaning.

### Compliance checker
Independently identifies medical, advertising, platform, disclosure, and privacy issues. Does not self-approve.

### Analytics/commercial analyst
Imports raw performance and touchpoints; distinguishes sourced, assisted, and exposed influence.

### Artifact checker
Applies verification rules and returns issues only.

## Partial protocol

On context or batch pressure, finish the current atomic record, flush the artifact, write a stable cursor, return `PARTIAL`, and do not summarize unprocessed records as completed.
