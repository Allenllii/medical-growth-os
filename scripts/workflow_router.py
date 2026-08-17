#!/usr/bin/env python3
import argparse,json,re

RULES=[
("compliance-review",["合规","审查","违规","广告法","医疗表述","隐私","发布审批","compliance"]),
("evidence-research",["循证","证据","论文","指南","临床试验","evidence card","医学主张","research"]),
("platform-build",["工程化","开发","产品","prd","架构","数据库","api","前端","agent","mcp","部署","测试","saas","build"]),
("program-90d",["90天","长期落地","路线图","sprint","整体推进","从零实施"]),
("expert-crm",["专家库","专家关系","专家匹配","专家联系","expert crm"]),
("interview-production",["采访","访谈","问题清单","主任","拍摄","采访包"]),
("topic-intelligence",["选题","热点","情报","机会雷达","每日选题"]),
("content-factory",["脚本","视频","图文","一鱼多吃","平台适配","内容矩阵","repurpose"]),
("analytics-learning",["数据复盘","hook","留存","完播","内容评分","增长实验","analytics"]),
("bd-revenue",["药企","器械","客户","bd","销售","proposal","报价","营收归因","account"])]
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--request",required=True); a=ap.parse_args(); q=a.request.lower()
 explicit=re.findall(r"(?:workflow[:= ]+|)(%s)"%"|".join(re.escape(x[0]) for x in RULES),q)
 scored=[]
 for wid,keys in RULES:
  matched=[k for k in keys if k.lower() in q]; scored.append((wid,matched))
 primary=explicit[0] if explicit else next((wid for wid,matched in scored if matched),None)
 matched=next((m for w,m in scored if w==primary),[])
 follow=[w for w,m in scored if m and w!=primary]
 result={"primary":primary,"follow_ups":follow,"confidence":0 if not primary else round(min(.99,.55+.1*max(1,len(matched))),2),"matched":matched,"reason":"explicit workflow" if explicit else ("first precedence match" if primary else "no workflow trigger")}
 print(json.dumps(result,ensure_ascii=False))
if __name__=="__main__": main()
