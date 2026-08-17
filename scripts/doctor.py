#!/usr/bin/env python3
import argparse,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
CAPS={"repository":["git","gh"],"runtime":["python"],"node":["node","npm"]}
def probe(cmd):
 p=shutil.which(cmd)
 if not p:return {"status":"missing"}
 try:
  r=subprocess.run([p,"--version"],capture_output=True,text=True,timeout=8); return {"status":"available" if r.returncode==0 else "degraded","path":p,"version":(r.stdout or r.stderr).splitlines()[0][:200]}
 except Exception as e:return {"status":"degraded","path":p,"error":str(e)}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--project-dir"); ap.add_argument("--json",action="store_true"); a=ap.parse_args(); tools={k:{x:probe(x) for x in xs} for k,xs in CAPS.items()}
 integrations={}
 if a.project_dir:
  root=Path(a.project_dir).resolve(); cfg=root/"integrations/config.json"; receipts=root/"integrations/receipts.jsonl"
  if cfg.exists():
   try:
    for cap,v in json.loads(cfg.read_text(encoding="utf-8-sig")).items(): integrations[cap]={"provider":v.get("provider"),"required":bool(v.get("required")),"status":"needs_runtime_mcp_probe"}
   except Exception as e: integrations={"config":{"status":"invalid","error":str(e)}}
  else: integrations={"config":{"status":"missing","expected":str(cfg)}}
  integrations["receipt_store"]={"status":"available" if receipts.exists() else "not_created","path":str(receipts)}
 result={"checked_at":datetime.now(timezone.utc).isoformat(),"tools":tools,"integrations":integrations,"mcp_next_action":"At runtime, query available connector tools for each configured provider, perform a read probe, and record connection status. Perform write probes only when the user authorizes the destination write."}; print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
