# Trigger routing

## Precedence

Choose the first matching route. Explicit workflow IDs override inference.

1. `compliance-review`: 合规、审查、违规、广告法、医疗表述、风险、隐私、发布审批。
2. `evidence-research`: 循证、证据、论文、指南、临床试验、Evidence Card、医学主张。
3. `platform-build`: 开发、工程化、产品、PRD、架构、数据库、API、前端、Agent、MCP、部署、测试、SaaS。
4. `program-90d`: 90天、长期落地、路线图、Sprint、从零实施、整体推进。
5. `expert-crm`: 专家库、专家关系、专家匹配、专家联系、CRM。
6. `interview-production`: 采访、访谈、问题清单、主任、拍摄、采访包。
7. `topic-intelligence`: 选题、热点、情报、机会雷达、每日选题。
8. `content-factory`: 脚本、视频、图文、一鱼多吃、平台适配、内容矩阵。
9. `analytics-learning`: 数据复盘、Hook、留存、完播、内容评分、增长实验。
10. `bd-revenue`: 药企、器械、客户、BD、销售、Proposal、报价、营收归因。

## Multi-intent requests

Return a primary workflow and ordered follow-ups. Do not merge workflows into one unbounded execution. Example:

`研究抑郁症数字疗法并做一期主任访谈` → primary `evidence-research`; follow-up `expert-crm`, `interview-production`, `content-factory`, `compliance-review`.

## Negative triggers

Do not trigger for generic health questions, personal diagnosis, clinical treatment decisions, or ordinary copywriting unrelated to medical content/business systems.

## Router contract

```json
{"primary":"platform-build","follow_ups":[],"confidence":0.93,"matched":["工程化","MCP"],"reason":"software implementation intent"}
```
