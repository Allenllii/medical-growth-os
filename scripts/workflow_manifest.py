WORKFLOWS={
"platform-build":["discovery","prd","architecture","data_model","api_contract","workflow_engine","integration_adapters","frontend","security","tests","observability","release"],
"program-90d":["foundation","research_pilot","expert_pilot","content_pilot","analytics_pilot","commercial_pilot","review_90d"],
"topic-intelligence":["source_registry","signal_batch","topic_backlog","topic_review"],
"evidence-research":["claim_decomposition","evidence_search","evidence_cards","medical_review"],
"expert-crm":["expert_scope","expert_records","dedupe","expert_match","outreach_approval"],
"interview-production":["expert_brief","interview_pack","production_plan","post_interview_handoff"],
"content-factory":["content_brief","master_content","master_approval","derivatives","content_handoff"],
"compliance-review":["risk_classification","deterministic_checks","judgmental_review","human_decision"],
"analytics-learning":["metric_contract","performance_import","cohort_analysis","learning_decisions"],
"bd-revenue":["account_brief","discovery_plan","interaction_record","opportunity_record","proposal_gate","attribution_review"]}

REFERENCES={
"platform-build":["workflow-platform-build.md","integration-matrix.md","domain-model.md","human-gates.md"],
"program-90d":["workflow-program-90d.md","workflows-index.md"],
"topic-intelligence":["workflow-research.md"],"evidence-research":["workflow-research.md","human-gates.md"],
"expert-crm":["workflow-experts.md","integration-matrix.md"],"interview-production":["workflow-experts.md","human-gates.md"],
"content-factory":["workflow-content.md"],"compliance-review":["workflow-content.md","human-gates.md"],
"analytics-learning":["workflow-growth.md","integration-matrix.md"],"bd-revenue":["workflow-growth.md","human-gates.md","integration-matrix.md"]}

HUMAN_GATES={
("evidence-research","medical_review"):"medical conclusion",
("expert-crm","outreach_approval"):"expert outreach",
("content-factory","master_approval"):"medical/editorial approval",
("compliance-review","human_decision"):"risk-specific compliance approval",
("bd-revenue","proposal_gate"):"pricing and proposal approval"}

CONTRACTS={
"platform-build":{
"discovery":["product/discovery.json"],"prd":["product/prd.md"],"architecture":["engineering/architecture.md"],
"data_model":["engineering/schema.sql","engineering/entity-contracts.json"],"api_contract":["engineering/openapi.yaml"],
"workflow_engine":["app/workflows"],"integration_adapters":["app/integrations"],"frontend":["app/frontend"],
"security":["engineering/security.md"],"tests":["tests","reports/test-results.json"],
"observability":["engineering/observability.md"],"release":["reports/release.json","ROLLBACK.md"]},
"program-90d":{"foundation":["product/program-charter.json"],"research_pilot":["reports/pilots/research.json"],"expert_pilot":["reports/pilots/expert.json"],"content_pilot":["reports/pilots/content.json"],"analytics_pilot":["reports/pilots/analytics.json"],"commercial_pilot":["reports/pilots/commercial.json"],"review_90d":["reports/90-day-review.json"]},
"topic-intelligence":{"source_registry":["research/source_registry.csv"],"signal_batch":["research/signals.jsonl"],"topic_backlog":["research/topic_backlog.csv"],"topic_review":["research/topic-review.json"]},
"evidence-research":{"claim_decomposition":["research/claims.jsonl"],"evidence_search":["research/evidence-search.jsonl"],"evidence_cards":["research/evidence-cards.jsonl"],"medical_review":["reviews/medical-review.json"]},
"expert-crm":{"expert_scope":["crm/expert-scope.json"],"expert_records":["crm/experts.csv"],"dedupe":["crm/expert-dedupe.json"],"expert_match":["crm/expert-matches.json"],"outreach_approval":["reviews/outreach-approval.json"]},
"interview-production":{"expert_brief":["interviews/expert-brief.md"],"interview_pack":["interviews/interview-pack.md"],"production_plan":["interviews/production-plan.json"],"post_interview_handoff":["interviews/handoff.json"]},
"content-factory":{"content_brief":["content/content-brief.json"],"master_content":["content/master.md"],"master_approval":["reviews/master-approval.json"],"derivatives":["content/derivatives.json"],"content_handoff":["content/handoff.json"]},
"compliance-review":{"risk_classification":["reviews/risk-classification.json"],"deterministic_checks":["reviews/deterministic-checks.json"],"judgmental_review":["reviews/judgmental-review.json"],"human_decision":["reviews/compliance-decision.json"]},
"analytics-learning":{"metric_contract":["analytics/event-contract.json"],"performance_import":["analytics/performance.csv"],"cohort_analysis":["analytics/cohort-analysis.json"],"learning_decisions":["analytics/learning-decisions.jsonl"]},
"bd-revenue":{"account_brief":["crm/account-brief.json"],"discovery_plan":["crm/discovery-plan.md"],"interaction_record":["crm/interactions.jsonl"],"opportunity_record":["crm/opportunities.csv"],"proposal_gate":["reviews/proposal-approval.json"],"attribution_review":["reports/attribution-review.json"]}}

PROGRAM_LINKS={"research_pilot":["topic-intelligence","evidence-research"],"expert_pilot":["expert-crm","interview-production"],"content_pilot":["content-factory","compliance-review"],"analytics_pilot":["analytics-learning"],"commercial_pilot":["bd-revenue"]}
