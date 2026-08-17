# Worker and checker contracts

Use a bounded worker only when the task can be isolated. Give it the workflow, step, exact input IDs, references, output path, retry number and previous issues.

Worker return:

```json
{"status":"PASS|FAIL|PARTIAL","workflow":"id","step":"id","artifact":"path","processed_ids":[],"cursor":null,"issues":[],"receipts":[],"metrics":{}}
```

Issue:

```json
{"severity":"CRITICAL|MAJOR|MINOR","location":"file/id/field","message":"specific defect","suggested_reset":"step-id"}
```

Checker rules:

- read the artifact and verification rules;
- report issues only;
- do not repair the artifact in the same pass;
- do not accept the producer's self-rating;
- bind PASS to the inspected artifact hash.

For independent workflows, workers may run in parallel. For a dependency chain, dispatch only ready steps.
