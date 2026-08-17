# Human gates

| Gate | Required actor | Required binding |
|---|---|---|
| medical conclusion | qualified medical reviewer | claim IDs, evidence IDs, artifact hash |
| R3/R4 compliance | named compliance reviewer | risk tier, issues, decision, artifact hash |
| expert outreach | relationship owner | recipient, channel, draft hash |
| recording/quote use | expert/authorized owner | consent or quote-approval receipt |
| pricing | commercial owner | scope/version and approved pricing boundary |
| proposal | commercial/legal owner | proposal hash and destination |
| publication | editor/publisher | approved content version hash and channel |
| patient-sensitive data | privacy/clinical owner | approved system and processing basis |

Approval record:

```json
{"gate":"publication","actor":"stable-user-id","decision":"APPROVED|REJECTED","decided_at":"ISO-8601","artifact_sha256":"64-hex","notes":"","receipt":"optional external receipt"}
```

UI confirmation alone is insufficient; enforce the gate in the server/workflow transition.
