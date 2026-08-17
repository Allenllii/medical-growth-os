#!/usr/bin/env python3
import argparse,json
from datetime import datetime,timezone
from pathlib import Path
DIRS=["product","engineering","research","crm","interviews","content","reviews","analytics","proposals","integrations","reports","artifacts"]
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--project-dir",required=True); a=ap.parse_args(); root=Path(a.project_dir).resolve()
 for d in DIRS: (root/d).mkdir(parents=True,exist_ok=True)
 meta=root/".medical-growth-os"; (meta/"progress").mkdir(parents=True,exist_ok=True)
 cfg=meta/"project.json"
 if not cfg.exists(): cfg.write_text(json.dumps({"schema_version":1,"created_at":datetime.now(timezone.utc).isoformat(),"data_policy":{"patient_sensitive":False},"integration_receipts":"integrations/receipts.jsonl"},ensure_ascii=False,indent=2),encoding="utf-8")
 integration_cfg=root/"integrations/config.json"
 if not integration_cfg.exists(): integration_cfg.write_text(json.dumps({"repository":{"provider":"github","required":False},"project_tracking":{"provider":"linear","required":False},"knowledge":{"provider":"notion","required":False},"crm":{"provider":"airtable","required":False},"database":{"provider":"supabase","required":False},"analytics":{"provider":"posthog","required":False},"monitoring":{"provider":"sentry","required":False},"deployment":{"provider":"vercel","required":False}},ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":"SCAFFOLDED","project_dir":str(root),"directories":DIRS},ensure_ascii=False))
if __name__=="__main__":main()
