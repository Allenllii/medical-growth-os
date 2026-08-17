#!/usr/bin/env python3
import argparse,csv,json,re,sys
from datetime import datetime
from pathlib import Path
from workflow_manifest import WORKFLOWS,HUMAN_GATES,CONTRACTS,PROGRAM_LINKS
SHA=re.compile(r"^[0-9a-fA-F]{64}$")
def text_has(path,groups):
 text=path.read_text(encoding="utf-8-sig").lower()
 return [name for name,terms in groups if not any(t.lower() in text for t in terms)]
def platform_semantics(project,step):
 root=Path(project).resolve(); issues=[]
 if step=="discovery":
  d=json.loads((root/"product/discovery.json").read_text(encoding="utf-8-sig"))
  for k in ("users","jobs","constraints"):
   if not d.get(k): issues.append(f"discovery_{k}_missing")
 elif step=="prd":
  missing=text_has(root/"product/prd.md",[("users",["user","用户"]),("scope",["scope","范围"]),("non_goals",["non-goal","不做"]),("requirements",["requirement","需求"]),("acceptance",["acceptance","验收"]),("nfr",["non-functional","nfr","非功能"])]); issues += [f"prd_section_missing:{x}" for x in missing]
 elif step=="architecture":
  missing=text_has(root/"engineering/architecture.md",[("context",["context","系统上下文"]),("components",["component","组件"]),("data",["data","数据"]),("security",["security","安全"]),("failure",["failure","故障","失败模式"])]); issues += [f"architecture_section_missing:{x}" for x in missing]
 elif step=="data_model":
  sql=(root/"engineering/schema.sql").read_text(encoding="utf-8-sig").lower()
  if len(re.findall(r"create\s+table",sql))<5: issues.append("schema_requires_at_least_5_tables")
  for entity in ("topic","evidence","expert","content","approval","audit"):
   if entity not in sql: issues.append(f"schema_core_entity_missing:{entity}")
  d=json.loads((root/"engineering/entity-contracts.json").read_text(encoding="utf-8-sig"))
  if not d.get("entities") or not isinstance(d["entities"],dict): issues.append("entity_contracts_entities_missing")
 elif step=="api_contract":
  text=(root/"engineering/openapi.yaml").read_text(encoding="utf-8-sig")
  for key in ("openapi:","info:","paths:"):
   if key not in text: issues.append(f"openapi_key_missing:{key}")
  if not re.search(r"(?m)^\s{2}/[^:]+:",text): issues.append("openapi_paths_empty")
 elif step in ("workflow_engine","integration_adapters","frontend"):
  folder={"workflow_engine":"app/workflows","integration_adapters":"app/integrations","frontend":"app/frontend"}[step]; p=root/folder
  exts={"workflow_engine":{'.py','.ts','.js','.go','.rs','.java'},"integration_adapters":{'.py','.ts','.js','.go','.rs','.java'},"frontend":{'.tsx','.jsx','.vue','.svelte','.html'}}[step]
  if not any(x.is_file() and x.suffix.lower() in exts and x.stat().st_size>40 for x in p.rglob("*")): issues.append(f"{step}_source_missing")
 elif step in ("security","observability"):
  path=root/("engineering/security.md" if step=="security" else "engineering/observability.md")
  groups=[("owners",["owner","负责人"]),("controls",["control","控制"]),("verification",["verify","验证"])]
  issues += [f"{step}_section_missing:{x}" for x in text_has(path,groups)]
 elif step=="tests":
  if not any(x.is_file() and ("test" in x.name.lower() or "spec" in x.name.lower()) and x.stat().st_size>20 for x in (root/"tests").rglob("*")): issues.append("test_sources_missing")
  d=json.loads((root/"reports/test-results.json").read_text(encoding="utf-8-sig"))
  if not isinstance(d.get("total"),int) or d.get("total",0)<=0: issues.append("tests_total_invalid")
  if d.get("failed")!=0: issues.append("tests_failed_nonzero")
  if d.get("critical_e2e") is not True: issues.append("critical_e2e_not_passed")
 elif step=="release":
  d=json.loads((root/"reports/release.json").read_text(encoding="utf-8-sig"))
  for k in ("commit","deployment_url","smoke_status","rollback_status"):
   if not d.get(k): issues.append(f"release_field_missing:{k}")
  if d.get("smoke_status")!="PASS": issues.append("release_smoke_not_passed")
  if d.get("rollback_status")!="PASS": issues.append("release_rollback_not_tested")
  if len((root/"ROLLBACK.md").read_text(encoding="utf-8-sig"))<50: issues.append("rollback_runbook_too_short")
 return issues
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--project-dir",required=True); ap.add_argument("--workflow",choices=WORKFLOWS,required=True); ap.add_argument("--step",required=True); a=ap.parse_args()
 if a.step not in WORKFLOWS[a.workflow]: raise SystemExit("step not in workflow")
 p=Path(a.project_dir).resolve()/"artifacts"/a.workflow/(a.step+".json"); issues=[]
 if not p.exists() or p.stat().st_size==0: issues.append("missing_or_empty")
 else:
  try:
   d=json.loads(p.read_text(encoding="utf-8-sig"))
   for k,val in (("workflow",a.workflow),("step",a.step),("status","PASS")):
    if d.get(k)!=val: issues.append(f"{k}_mismatch")
   declared=d.get("deliverables") or []
   required=CONTRACTS[a.workflow][a.step]
   if sorted(declared)!=sorted(required): issues.append("deliverables_contract_mismatch")
   for rel in required:
    target=Path(a.project_dir).resolve()/rel
    if not target.exists(): issues.append(f"deliverable_missing:{rel}")
    elif target.is_file() and target.stat().st_size==0: issues.append(f"deliverable_empty:{rel}")
    elif target.is_dir() and not any(x.is_file() for x in target.rglob("*")): issues.append(f"deliverable_directory_empty:{rel}")
    elif target.suffix==".json":
     try: json.loads(target.read_text(encoding="utf-8-sig"))
     except Exception as e: issues.append(f"deliverable_json_invalid:{rel}:{e}")
    elif target.suffix==".jsonl":
     try:
      for line in target.read_text(encoding="utf-8-sig").splitlines(): json.loads(line)
     except Exception as e: issues.append(f"deliverable_jsonl_invalid:{rel}:{e}")
    elif target.suffix==".csv":
     try:
      with target.open(encoding="utf-8-sig",newline="") as f:
       if not next(csv.reader(f),[]): issues.append(f"deliverable_csv_header_missing:{rel}")
     except Exception as e: issues.append(f"deliverable_csv_invalid:{rel}:{e}")
   if not isinstance(d.get("checks"),list) or not d.get("checks"): issues.append("checks_empty")
   elif any(not isinstance(x,str) or len(x.strip())<3 for x in d["checks"]): issues.append("checks_invalid")
   if a.workflow=="platform-build": issues += platform_semantics(a.project_dir,a.step)
   if HUMAN_GATES.get((a.workflow,a.step)):
    x=d.get("approval",{})
    for k in ("actor","decision","decided_at","artifact_sha256"):
     if not x.get(k): issues.append(f"approval_{k}_missing")
    if x.get("decision")!="APPROVED": issues.append("approval_not_approved")
    try: datetime.fromisoformat(str(x.get("decided_at","")).replace("Z","+00:00"))
    except Exception: issues.append("approval_date_invalid")
    if x.get("artifact_sha256") and not SHA.match(x["artifact_sha256"]): issues.append("approval_hash_invalid")
    if not SHA.match(str(d.get("subject_sha256",""))): issues.append("subject_hash_invalid")
    elif x.get("artifact_sha256")!=d.get("subject_sha256"): issues.append("approval_subject_hash_mismatch")
    state_path=Path(a.project_dir).resolve()/".medical-growth-os"/"state.json"
    try:
     state=json.loads(state_path.read_text(encoding="utf-8-sig")); ordered=WORKFLOWS[a.workflow]; idx=ordered.index(a.step)
     expected_hash=state["workflows"][a.workflow]["steps"][ordered[idx-1]]["deliverable_sha256"] if idx else None
     if expected_hash and d.get("subject_sha256")!=expected_hash: issues.append("approval_not_bound_to_upstream")
    except Exception as e: issues.append(f"approval_state_check_failed:{e}")
   if a.workflow=="program-90d" and a.step in PROGRAM_LINKS:
    state=json.loads((Path(a.project_dir).resolve()/".medical-growth-os"/"state.json").read_text(encoding="utf-8-sig"))
    for linked in PROGRAM_LINKS[a.step]:
     if state.get("workflows",{}).get(linked,{}).get("status")!="completed": issues.append(f"linked_workflow_incomplete:{linked}")
   if a.workflow=="program-90d" and a.step=="review_90d":
    review=json.loads((Path(a.project_dir).resolve()/"reports/90-day-review.json").read_text(encoding="utf-8-sig"))
    for key in ("production_efficiency","evidence_traceability","qualified_opportunities","decision"):
     if key not in review: issues.append(f"review_field_missing:{key}")
  except Exception as e: issues.append(f"invalid_json:{e}")
 print(json.dumps({"status":"PASS" if not issues else "FAIL","workflow":a.workflow,"step":a.step,"artifact":str(p),"issues":issues},ensure_ascii=False,indent=2)); return 0 if not issues else 1
if __name__=="__main__":sys.exit(main())
