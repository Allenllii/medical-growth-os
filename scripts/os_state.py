#!/usr/bin/env python3
import argparse, csv, hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

STEPS=[("charter",[]),("schema",["charter"]),("sources",["charter"]),("topic_backlog",["sources"]),("evidence",["topic_backlog"]),("experts",["schema"]),("interview_pack",["evidence","experts"]),("master_content",["interview_pack"]),("repurpose",["master_content"]),("compliance",["evidence","repurpose"]),("publish_record",["compliance"]),("performance",["publish_record"]),("opportunities",["performance"]),("review_90d",["opportunities"])]
EXPECTED={"charter":".medical-growth-os/charter.json","schema":"data/schema.json","sources":"research/source_registry.csv","topic_backlog":"content/topic_backlog.csv","evidence":"research/evidence_cards.jsonl","experts":"crm/experts.csv","interview_pack":"content/interview_pack.md","master_content":"content/master_content.md","repurpose":"content/repurposed_assets.json","compliance":"reviews/compliance_review.json","publish_record":"content/publish_records.csv","performance":"analytics/content_performance.csv","opportunities":"crm/opportunities.csv","review_90d":"reports/90_day_review.md"}
REFS={"charter":["product-contract.md"],"schema":["data-model.md"],"sources":["evidence-compliance.md"],"topic_backlog":["content-system.md","evidence-compliance.md"],"evidence":["evidence-compliance.md","verification-rules.md"],"experts":["commercial-system.md","data-model.md"],"interview_pack":["content-system.md","evidence-compliance.md"],"master_content":["content-system.md"],"repurpose":["content-system.md"],"compliance":["evidence-compliance.md","verification-rules.md"],"publish_record":["data-model.md","verification-rules.md"],"performance":["content-system.md","data-model.md"],"opportunities":["commercial-system.md","data-model.md"],"review_90d":["product-contract.md","verification-rules.md"]}
def now(): return datetime.now(timezone.utc).isoformat()
def sp(project): return Path(project).resolve()/".medical-growth-os"/"state.json"
def expected(project,key): return (Path(project).resolve()/EXPECTED[key]).resolve()
def digest(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(project):
 p=sp(project)
 if not p.exists(): raise SystemExit("State missing; run init")
 return json.loads(p.read_text(encoding="utf-8"))
def save(project,d):
 p=sp(project); p.parent.mkdir(parents=True,exist_ok=True); t=p.with_suffix(".tmp"); t.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8"); t.replace(p)
def issue_list(raw):
 if not raw: return []
 try:
  v=json.loads(raw); return v if isinstance(v,list) else [v]
 except Exception: return [{"severity":"MAJOR","location":"step","message":raw,"suggested_reset":None}]
def audit(project,d):
 changed=[]
 ordered=[x[0] for x in STEPS]
 for key in ordered:
  st=d["steps"][key]
  if st["status"]!="completed": continue
  p=expected(project,key)
  if not p.exists() or digest(p)!=st.get("output_sha256"):
   changed.append(key)
   start=ordered.index(key)
   for downstream in ordered[start:]:
    ds=d["steps"][downstream]
    if ds["status"]!="skipped": ds.update(status="failed" if downstream==key else "pending",output=None,output_sha256=None,issues=[{"severity":"CRITICAL","location":str(p),"message":"upstream artifact missing or hash mismatch","suggested_reset":key}] if downstream==key else [])
   break
 if changed: d["updated_at"]=now(); save(project,d)
 return changed
def partial_structure(path):
 if not path.exists() or path.stat().st_size==0: return "partial artifact missing or empty"
 try:
  if path.suffix==".json": json.loads(path.read_text(encoding="utf-8-sig"))
  elif path.suffix==".jsonl":
   for line in path.read_text(encoding="utf-8-sig").splitlines(): json.loads(line)
  elif path.suffix==".csv":
   with path.open(encoding="utf-8-sig",newline="") as f:
    if not next(csv.reader(f),[]): return "partial CSV header missing"
  elif path.suffix not in (".md",".txt"): return f"unsupported partial artifact type: {path.suffix}"
 except Exception as e: return f"invalid partial artifact: {e}"
 return None
def init(a):
 p=sp(a.project_dir)
 if p.exists() and not a.force: print(json.dumps({"status":"EXISTS","state":str(p)},ensure_ascii=False)); return 0
 through=[x[0] for x in STEPS].index(a.through); selected=set(x[0] for x in STEPS[:through+1])
 d={"schema_version":2,"created_at":now(),"updated_at":now(),"through":a.through,"steps":{k:{"status":"pending" if k in selected else "skipped","dependencies":deps,"attempts":0,"output":None,"output_sha256":None,"issues":[]} for k,deps in STEPS},"events":[]}; save(a.project_dir,d); print(json.dumps({"status":"INITIALIZED","state":str(p),"through":a.through},ensure_ascii=False)); return 0
def nxt(a):
 d=load(a.project_dir); bad=audit(a.project_dir,d)
 if bad: print(json.dumps({"action":"repair","steps":bad,"message":"completed artifact integrity failed"},ensure_ascii=False)); return 0
 for key,deps in STEPS:
  s=d["steps"][key]
  if s["status"]=="skipped": continue
  if s["status"]=="blocked": print(json.dumps({"action":"escalate","step":key,"issues":s["issues"]},ensure_ascii=False)); return 0
  if s["status"] in ("pending","failed","partial") and all(d["steps"][x]["status"] in ("completed","skipped") for x in deps):
   pf=Path(a.project_dir).resolve()/".medical-growth-os"/"progress"/(key+".json")
   print(json.dumps({"action":"execute","step":key,"attempt":s["attempts"]+1,"expected_output":str(expected(a.project_dir,key)),"previous_issues":s["issues"],"references":REFS[key],"resume":s["status"]=="partial","progress_file":str(pf)},ensure_ascii=False)); return 0
 print(json.dumps({"action":"complete","message":"All selected steps completed","through":d["through"]},ensure_ascii=False)); return 2
def setstep(a):
 d=load(a.project_dir); s=d["steps"][a.step]
 if s["status"]=="skipped": raise SystemExit("cannot set skipped step")
 deps=s["dependencies"]
 if a.status=="PASS":
  if not all(d["steps"][x]["status"] in ("completed","skipped") for x in deps): raise SystemExit("dependencies incomplete")
  p=Path(a.output or "").resolve(); exp=expected(a.project_dir,a.step)
  if p!=exp: raise SystemExit(f"output must equal expected path: {exp}")
  validator=Path(__file__).with_name("validate_artifact.py")
  cp=subprocess.run([sys.executable,str(validator),"--project-dir",str(Path(a.project_dir).resolve()),"--step",a.step],capture_output=True,text=True,encoding="utf-8")
  if cp.returncode: print(cp.stdout,end=""); raise SystemExit("validator rejected PASS")
  s.update(status="completed",output=str(exp),output_sha256=digest(exp),issues=[],completed_at=now())
 elif a.status=="PARTIAL":
  pf=Path(a.project_dir).resolve()/".medical-growth-os"/"progress"/(a.step+".json")
  if not pf.exists(): raise SystemExit("PARTIAL requires progress file")
  try: prog=json.loads(pf.read_text(encoding="utf-8-sig"))
  except Exception as e: raise SystemExit(f"invalid progress JSON: {e}")
  for k in ("cursor","processed","artifact","updated_at"):
   if k not in prog: raise SystemExit(f"progress missing {k}")
  raw=Path(prog["artifact"]); artifact=raw if raw.is_absolute() else Path(a.project_dir).resolve()/raw
  if artifact.resolve()!=expected(a.project_dir,a.step): raise SystemExit(f"partial artifact must use expected path: {expected(a.project_dir,a.step)}")
  defect=partial_structure(artifact)
  if defect: raise SystemExit(defect)
  validator=Path(__file__).with_name("validate_artifact.py")
  cp=subprocess.run([sys.executable,str(validator),"--project-dir",str(Path(a.project_dir).resolve()),"--step",a.step],capture_output=True,text=True,encoding="utf-8")
  if cp.returncode: print(cp.stdout,end=""); raise SystemExit("partial artifact failed structural validator")
  s.update(status="partial",issues=issue_list(a.issues),progress=str(pf),output=str(artifact.resolve()))
 else:
  s["attempts"]+=1; s["issues"]=issue_list(a.issues) or [{"severity":"MAJOR","location":a.step,"message":"unspecified failure","suggested_reset":a.step}]; s["status"]="blocked" if s["attempts"]>=3 else "failed"
 d["updated_at"]=now(); d["events"].append({"at":now(),"step":a.step,"result":a.status,"issues":s["issues"]}); save(a.project_dir,d); print(json.dumps({"step":a.step,"status":s["status"],"attempts":s["attempts"]},ensure_ascii=False)); return 0
def reset(a):
 d=load(a.project_dir); start=[x[0] for x in STEPS].index(a.step)
 for key,_ in STEPS[start:]:
  if d["steps"][key]["status"]!="skipped": d["steps"][key].update(status="pending",attempts=0,output=None,output_sha256=None,issues=[])
 d["updated_at"]=now(); d["events"].append({"at":now(),"step":a.step,"result":"RESET_DOWNSTREAM"}); save(a.project_dir,d); print(json.dumps({"status":"RESET","from":a.step},ensure_ascii=False)); return 0
def status(a):
 d=load(a.project_dir); bad=audit(a.project_dir,d); d=load(a.project_dir); counts={}
 for s in d["steps"].values(): counts[s["status"]]=counts.get(s["status"],0)+1
 print(json.dumps({"updated_at":d["updated_at"],"integrity_resets":bad,"counts":counts,"steps":{k:v["status"] for k,v in d["steps"].items()}},ensure_ascii=False,indent=2)); return 0
def main():
 ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest="cmd",required=True)
 p=sub.add_parser("init"); p.add_argument("--project-dir",required=True); p.add_argument("--through",choices=[x[0] for x in STEPS],default="review_90d"); p.add_argument("--force",action="store_true")
 p=sub.add_parser("next"); p.add_argument("--project-dir",required=True)
 p=sub.add_parser("set"); p.add_argument("step",choices=[x[0] for x in STEPS]); p.add_argument("--status",choices=["PASS","FAIL","PARTIAL"],required=True); p.add_argument("--output"); p.add_argument("--issues",default=""); p.add_argument("--project-dir",required=True)
 p=sub.add_parser("reset"); p.add_argument("step",choices=[x[0] for x in STEPS]); p.add_argument("--project-dir",required=True)
 p=sub.add_parser("status"); p.add_argument("--project-dir",required=True)
 a=ap.parse_args(); return {"init":init,"next":nxt,"set":setstep,"reset":reset,"status":status}[a.cmd](a)
if __name__=="__main__": sys.exit(main())
