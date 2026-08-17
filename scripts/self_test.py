#!/usr/bin/env python3
import json,os,subprocess,sys,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
def run(args,ok=0):
 env=dict(os.environ); env["PYTHONIOENCODING"]="utf-8"; env["PYTHONUTF8"]="1"
 p=subprocess.run([sys.executable,"-X","utf8",*map(str,args)],capture_output=True,text=True,encoding="utf-8",env=env);
 if p.returncode!=ok: raise AssertionError(repr(args)+": "+str(p.returncode)+" | stdout="+repr(p.stdout)+" | stderr="+repr(p.stderr))
 return p.stdout
def main():
 r=json.loads(run([HERE/"workflow_router.py","--request","把医疗内容AI OS工程化，设计数据库API和MCP"])); assert r["primary"]=="platform-build"
 cases={"90天整体推进":"program-90d","医疗选题机会雷达":"topic-intelligence","研究指南和Evidence Card":"evidence-research","建立专家库":"expert-crm","准备主任采访包":"interview-production","生成视频图文内容矩阵":"content-factory","做医疗合规审查":"compliance-review","复盘完播和Hook":"analytics-learning","准备药企BD Proposal":"bd-revenue"}
 for query,expected in cases.items(): assert json.loads(run([HERE/"workflow_router.py","--request",query]))["primary"]==expected
 assert json.loads(run([HERE/"workflow_router.py","--request","我头痛应该吃什么药"]))["primary"] is None
 with tempfile.TemporaryDirectory() as td:
  run([HERE/"scaffold_project.py","--project-dir",td]); run([HERE/"orchestrator.py","init","--project-dir",td,"--workflow","platform-build"])
  n=json.loads(run([HERE/"orchestrator.py","next","--project-dir",td,"--workflow","platform-build"])); assert n["step"]=="discovery"
  actual=Path(td)/"product/discovery.json"; actual.write_text(json.dumps({"users":["editor"],"jobs":["build platform"],"constraints":["human gates"]}),encoding="utf-8")
  p=Path(n["output"]); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps({"workflow":"platform-build","step":"discovery","status":"PASS","deliverables":["product/discovery.json"],"checks":["schema"]}),encoding="utf-8")
  run([HERE/"validate_artifact.py","--project-dir",td,"--workflow","platform-build","--step","discovery"])
  run([HERE/"orchestrator.py","set","--project-dir",td,"--workflow","platform-build","--step","discovery","--status","PASS","--output",p])
  n2=json.loads(run([HERE/"orchestrator.py","next","--project-dir",td,"--workflow","platform-build"])); assert n2["step"]=="prd"
 print(json.dumps({"status":"PASS","tests":["10-workflow-routing","negative-routing","scaffold","state","deliverable-contract","artifact-validation","transition"]}))
if __name__=="__main__":main()
