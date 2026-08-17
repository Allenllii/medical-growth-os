#!/usr/bin/env python3
import argparse,hashlib,json,subprocess,sys
from datetime import datetime,timezone
from pathlib import Path
from workflow_manifest import WORKFLOWS,REFERENCES,HUMAN_GATES,CONTRACTS
def now(): return datetime.now(timezone.utc).isoformat()
def state_path(project): return Path(project).resolve()/".medical-growth-os"/"state.json"
def load(project):
 p=state_path(project)
 if not p.exists(): raise SystemExit("state missing: run init")
 return json.loads(p.read_text(encoding="utf-8-sig"))
def save(project,d):
 p=state_path(project); p.parent.mkdir(parents=True,exist_ok=True); t=p.with_suffix(".tmp"); t.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding="utf-8"); t.replace(p)
def out_path(project,w,s): return Path(project).resolve()/"artifacts"/w/(s+".json")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bundle_sha(project,rels):
 h=hashlib.sha256(); root=Path(project).resolve()
 for rel in sorted(rels):
  p=root/rel; h.update(rel.encode())
  files=[p] if p.is_file() else sorted(x for x in p.rglob("*") if x.is_file())
  for f in files: h.update(str(f.relative_to(root)).encode()); h.update(f.read_bytes())
 return h.hexdigest()
def init(a):
 d=load(a.project_dir) if state_path(a.project_dir).exists() else {"schema_version":3,"created_at":now(),"workflows":{},"events":[]}
 if a.workflow not in d["workflows"] or a.force:
  d["workflows"][a.workflow]={"status":"active","steps":{s:{"status":"pending","attempts":0,"issues":[],"output":None,"sha256":None,"deliverable_sha256":None} for s in WORKFLOWS[a.workflow]}}
 d["updated_at"]=now(); save(a.project_dir,d); print(json.dumps({"status":"INITIALIZED","workflow":a.workflow,"state":str(state_path(a.project_dir))},ensure_ascii=False)); return 0
def audit(project,wid,wf):
 bad=[]
 for s,v in wf["steps"].items():
  if v["status"]=="completed" and (not v.get("output") or not Path(v["output"]).exists() or sha(v["output"])!=v.get("sha256") or bundle_sha(project,CONTRACTS[wid][s])!=v.get("deliverable_sha256")): bad.append(s)
 if bad:
  ordered=list(wf["steps"]); start=min(ordered.index(x) for x in bad)
  for s in ordered[start:]: wf["steps"][s].update(status="failed" if s in bad else "pending",output=None,sha256=None,deliverable_sha256=None,issues=[{"severity":"CRITICAL","message":"artifact integrity failed"}] if s in bad else [])
 return bad
def nxt(a):
 d=load(a.project_dir); wf=d["workflows"].get(a.workflow)
 if not wf: raise SystemExit("workflow missing: run init")
 bad=audit(a.project_dir,a.workflow,wf)
 if bad: save(a.project_dir,d); print(json.dumps({"action":"repair","workflow":a.workflow,"steps":bad},ensure_ascii=False)); return 0
 for s,v in wf["steps"].items():
  if v["status"]=="blocked": print(json.dumps({"action":"escalate","workflow":a.workflow,"step":s,"issues":v["issues"]},ensure_ascii=False)); return 0
  if v["status"] in ("pending","failed","partial"):
   p=out_path(a.project_dir,a.workflow,s)
   completed_inputs=[x.get("output") for x in wf["steps"].values() if x.get("status")=="completed" and x.get("output")]
   checker=[sys.executable,str(Path(__file__).with_name("validate_artifact.py")),"--project-dir",str(Path(a.project_dir).resolve()),"--workflow",a.workflow,"--step",s]
   print(json.dumps({"action":"execute","workflow":a.workflow,"step":s,"attempt":v["attempts"]+1,"inputs":completed_inputs,"references":REFERENCES[a.workflow]+["verification-rules.md","agent-contracts.md"],"required_deliverables":CONTRACTS[a.workflow][s],"output":str(p),"human_gate":HUMAN_GATES.get((a.workflow,s)),"checker":checker,"previous_issues":v["issues"],"progress_file":str(Path(a.project_dir).resolve()/".medical-growth-os"/"progress"/a.workflow/(s+".json"))},ensure_ascii=False)); return 0
 wf["status"]="completed"; save(a.project_dir,d); print(json.dumps({"action":"complete","workflow":a.workflow},ensure_ascii=False)); return 2
def parse_issues(raw):
 if not raw:return []
 try:return json.loads(raw)
 except:return [{"severity":"MAJOR","message":raw}]
def setstep(a):
 d=load(a.project_dir); wf=d["workflows"][a.workflow]; v=wf["steps"][a.step]
 if a.status=="PASS":
  ordered=list(wf["steps"]); idx=ordered.index(a.step)
  if any(wf["steps"][s]["status"]!="completed" for s in ordered[:idx]): raise SystemExit("upstream steps incomplete")
  expected=out_path(a.project_dir,a.workflow,a.step).resolve(); actual=Path(a.output or "").resolve()
  if actual!=expected or not actual.exists() or actual.stat().st_size==0: raise SystemExit(f"PASS requires non-empty expected output: {expected}")
  validator=Path(__file__).with_name("validate_artifact.py")
  cp=subprocess.run([sys.executable,str(validator),"--project-dir",str(Path(a.project_dir).resolve()),"--workflow",a.workflow,"--step",a.step],capture_output=True,text=True,encoding="utf-8")
  if cp.returncode: print(cp.stdout,end=""); raise SystemExit("validator rejected PASS")
  payload=json.loads(actual.read_text(encoding="utf-8-sig"))
  v.update(status="completed",output=str(actual),sha256=sha(actual),deliverable_sha256=bundle_sha(a.project_dir,payload["deliverables"]),issues=[],completed_at=now())
 elif a.status=="PARTIAL":
  pf=Path(a.project_dir).resolve()/".medical-growth-os"/"progress"/a.workflow/(a.step+".json")
  if not pf.exists(): raise SystemExit("PARTIAL requires progress file")
  prog=json.loads(pf.read_text(encoding="utf-8-sig"))
  if any(k not in prog for k in ("cursor","processed","artifact","updated_at")): raise SystemExit("invalid progress contract")
  artifact=Path(prog["artifact"]); artifact=artifact if artifact.is_absolute() else Path(a.project_dir).resolve()/artifact
  if artifact.resolve()!=out_path(a.project_dir,a.workflow,a.step).resolve() or not artifact.exists(): raise SystemExit("PARTIAL artifact must exist at expected workflow output")
  payload=json.loads(artifact.read_text(encoding="utf-8-sig"))
  if payload.get("workflow")!=a.workflow or payload.get("step")!=a.step or payload.get("status")!="PARTIAL" or not payload.get("deliverables"): raise SystemExit("invalid PARTIAL artifact envelope")
  v.update(status="partial",issues=parse_issues(a.issues),progress=str(pf),output=str(artifact.resolve()))
 else:
  v["attempts"]+=1; v["issues"]=parse_issues(a.issues) or [{"severity":"MAJOR","message":"unspecified failure"}]; v["status"]="blocked" if v["attempts"]>=3 else "failed"
 d["updated_at"]=now(); d["events"].append({"at":now(),"workflow":a.workflow,"step":a.step,"result":a.status}); save(a.project_dir,d); print(json.dumps({"workflow":a.workflow,"step":a.step,"status":v["status"],"attempts":v["attempts"]},ensure_ascii=False)); return 0
def status(a):
 d=load(a.project_dir); print(json.dumps({w:{"status":x["status"],"steps":{s:v["status"] for s,v in x["steps"].items()}} for w,x in d["workflows"].items()},ensure_ascii=False,indent=2)); return 0
def main():
 ap=argparse.ArgumentParser(); sub=ap.add_subparsers(dest="cmd",required=True)
 p=sub.add_parser("init"); p.add_argument("--project-dir",required=True); p.add_argument("--workflow",choices=WORKFLOWS,required=True); p.add_argument("--force",action="store_true")
 p=sub.add_parser("next"); p.add_argument("--project-dir",required=True); p.add_argument("--workflow",choices=WORKFLOWS,required=True)
 p=sub.add_parser("set"); p.add_argument("--project-dir",required=True); p.add_argument("--workflow",choices=WORKFLOWS,required=True); p.add_argument("--step",required=True); p.add_argument("--status",choices=["PASS","FAIL","PARTIAL"],required=True); p.add_argument("--output"); p.add_argument("--issues",default="")
 p=sub.add_parser("status"); p.add_argument("--project-dir",required=True)
 a=ap.parse_args(); return {"init":init,"next":nxt,"set":setstep,"status":status}[a.cmd](a)
if __name__=="__main__": sys.exit(main())
