#!/usr/bin/env python3
import argparse,csv,json,sys
from pathlib import Path
EXPECTED={"charter":(".medical-growth-os/charter.json",["mission","mvp_scope","owners","success_tests"]),"schema":("data/schema.json",["entities"]),"sources":("research/source_registry.csv",["source_id","source_type","authority_tier","url","update_cadence"]),"topic_backlog":("content/topic_backlog.csv",["topic_id","title","viral_score","authority_score","risk_score","opportunity_score","status"]),"evidence":("research/evidence_cards.jsonl",["evidence_id","claim","evidence_type","limitations","citation","permitted_wording","prohibited_wording","reviewer","review_status"]),"experts":("crm/experts.csv",["expert_id","name","institution","specialties","relationship_stage","contact_permission"]),"interview_pack":("content/interview_pack.md",["Evidence","核心问题","追问","合规"]),"master_content":("content/master_content.md",["Audience","Hook","Claim-Evidence","Risk"]),"repurpose":("content/repurposed_assets.json",["assets"]),"compliance":("reviews/compliance_review.json",["risk_tier","issues","human_decision","approved_by","approved_at","approved_version_hash"]),"publish_record":("content/publish_records.csv",["content_id","version_hash","approval_id","approved_by","approved_at","status"]),"performance":("analytics/content_performance.csv",["content_id","channel","observation_window","views"]),"opportunities":("crm/opportunities.csv",["opportunity_id","company_id","stage","source_type","evidence_interaction_ids"]),"review_90d":("reports/90_day_review.md",["生产效率","证据可追溯","商业机会"])}
def empty(v): return v is None or v=="" or v==[] or v=={}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--project-dir",required=True); ap.add_argument("--step",required=True,choices=EXPECTED); a=ap.parse_args(); rel,req=EXPECTED[a.step]; p=Path(a.project_dir).resolve()/rel; issues=[]; rows=[]
 if not p.exists() or p.stat().st_size==0: issues.append(f"missing_or_empty:{rel}")
 elif p.suffix==".json":
  try:
   data=json.loads(p.read_text(encoding="utf-8")); issues += [f"missing_or_empty_key:{k}" for k in req if k not in data or empty(data[k])]
   if a.step=="compliance" and data.get("risk_tier") in ("R3","R4") and str(data.get("human_decision","")).upper() not in ("APPROVED","REJECTED"): issues.append("invalid_human_decision_for_high_risk")
  except Exception as e: issues.append(f"invalid_json:{e}")
 elif p.suffix==".jsonl":
  ids=set()
  for n,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
   try:
    row=json.loads(line); issues += [f"line_{n}_missing_or_empty:{k}" for k in req if k not in row or empty(row[k])]
    rid=row.get("evidence_id");
    if rid in ids: issues.append(f"duplicate_id:{rid}")
    ids.add(rid)
   except Exception as e: issues.append(f"line_{n}_invalid_json:{e}")
 elif p.suffix==".csv":
  with p.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
  fields=list(rows[0].keys()) if rows else []
  issues += [f"missing_column:{k}" for k in req if k not in fields]
  if rows:
   idcol=next((x for x in fields if x.endswith("_id")),None); seen=set()
   for n,row in enumerate(rows,2):
    issues += [f"row_{n}_empty:{k}" for k in req if k in row and empty(row[k])]
    if idcol and row.get(idcol) in seen: issues.append(f"duplicate_id:{row.get(idcol)}")
    if idcol: seen.add(row.get(idcol))
 else:
  text=p.read_text(encoding="utf-8"); issues += [f"missing_section:{k}" for k in req if k.lower() not in text.lower()]
 print(json.dumps({"status":"PASS" if not issues else "FAIL","step":a.step,"artifact":str(p),"issues":issues},ensure_ascii=False,indent=2)); return 0 if not issues else 1
if __name__=="__main__": sys.exit(main())
