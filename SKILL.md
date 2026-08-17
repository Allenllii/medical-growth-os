---
name: medical-growth-os
description: Run resumable, state-driven, multi-stage medical-content and B2B-growth programs that connect topic intelligence, medical evidence, expert relationships, interviews, content production, compliance review, analytics, qualified leads, and revenue influence. Use when Codex is asked to build or operate “医见中国/China Med Lens”, a brain-health brand, a Medical Content OS/Medical Growth OS, a 30/90-day content program, a medical expert CRM, evidence-backed medical content, pharma/device BD, or any long-running workflow that must survive interruptions, use checkpoints, validate every stage, and continue across sessions.
---

# Medical Growth OS

<HARD-GATE>
1. Always read external state before deciding the next action; never infer completion from chat history.
2. Never publish, contact experts, quote commercially, approve medical claims, or process patient-level data without an explicit human approval step.
3. Never mark a step complete until its declared artifact exists and the deterministic validator passes.
4. Never retry blindly: pass `previous_issues` into the repair attempt. Escalate after 3 failed attempts.
5. Never mix editorial conclusions with sponsor demands. Preserve evidence conclusions and disclose commercial relationships.
6. Never create every module at once. Execute only the next state action and keep the first 90 days inside the MVP boundary.
</HARD-GATE>

## Operating principle

Build a traceable loop:

`Topic → Evidence → Expert → Interview → Content → Compliance → Publish record → Performance → Opportunity`

Treat AI as a workflow participant, not the final medical or commercial authority. Prefer scripts for state, counting, schema checks, deduplication, and assembly. Use human judgment for medical conclusions, compliance approval, expert contact, pricing, proposals, patient data, and publication.

## Start or resume

1. Set `SKILL_ROOT` to this skill directory and `PROJECT_DIR` to the user's working directory.
2. Read [references/product-contract.md](references/product-contract.md) and [references/workflow-states.md](references/workflow-states.md).
3. Initialize once:

```powershell
python "$SKILL_ROOT/scripts/os_state.py" init --project-dir "$PROJECT_DIR"
```

4. On every session start:

```powershell
python "$SKILL_ROOT/scripts/os_state.py" next --project-dir "$PROJECT_DIR"
```

Exit code `0` returns the next JSON action. Exit code `2` means all selected phases are complete.

5. Execute only the returned action. Load only the references listed in that action.
6. Validate the artifact:

```powershell
python "$SKILL_ROOT/scripts/validate_artifact.py" --project-dir "$PROJECT_DIR" --step STEP_KEY
```

7. Record PASS or FAIL:

```powershell
python "$SKILL_ROOT/scripts/os_state.py" set STEP_KEY --status PASS --output PATH --project-dir "$PROJECT_DIR"
python "$SKILL_ROOT/scripts/os_state.py" set STEP_KEY --status FAIL --issues "ISSUES" --project-dir "$PROJECT_DIR"
```

8. Print progress:

```powershell
python "$SKILL_ROOT/scripts/os_state.py" status --project-dir "$PROJECT_DIR"
```

## Execution model

For substantial scans, research batches, or independent checks, dispatch bounded subagents when available. Give each subagent only: its role file, the required reference files, the target artifact path, the current state slice, and `previous_issues`. The orchestrator must not duplicate the subagent's work.

Use the shared return contract from [references/agent-contracts.md](references/agent-contracts.md): `PASS`, `FAIL`, or `PARTIAL`. A checker reports issues but does not repair its own target. On `PARTIAL`, persist the cursor and resume from it.

## Reference routing

- Strategy, users, value proposition, MVP boundary: [product-contract.md](references/product-contract.md)
- States, dependencies, gates, artifacts: [workflow-states.md](references/workflow-states.md)
- Entities, fields, relations, attribution: [data-model.md](references/data-model.md)
- Research, Evidence Cards, risk tiers: [evidence-compliance.md](references/evidence-compliance.md)
- Columns, formats, interview and repurposing: [content-system.md](references/content-system.md)
- Expert CRM, company CRM, BD and revenue influence: [commercial-system.md](references/commercial-system.md)
- Deterministic and judgmental checks: [verification-rules.md](references/verification-rules.md)
- Retry, reset and known failure patterns: [anti-patterns.md](references/anti-patterns.md)
- Subagent prompts and structured returns: [agent-contracts.md](references/agent-contracts.md)

## MVP success test

Within 90 days, prove all three:

1. Evidence-backed medical content is produced faster with lower human minutes per published asset.
2. Every material medical claim is traceable to an Evidence Card and an approval record.
3. Content generates or materially advances identifiable expert relationships or qualified commercial opportunities.

Do not expand to a generic external SaaS until these three are supported by real records.
