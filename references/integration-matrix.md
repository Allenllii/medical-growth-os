# Integration and tool matrix

## Selection rule

For each operation: native tool → connected MCP/app → official CLI/API → browser UI. Never scrape a UI when a semantic connector can perform the operation.

## Capability map

| Capability | Preferred integration | Alternatives | Writes require |
|---|---|---|---|
| source discovery | native web search | browser | authoritative source verification |
| evidence library | Zotero | Notion, Google Drive | library write confirmation |
| repository/CI/issues/releases | GitHub | `git` + `gh` CLI | verified commit/issue/release receipt |
| product/project tracking | Linear | Asana, Monday.com, GitHub Issues | project and issue IDs |
| expert/company CRM | Airtable | HubSpot, Notion, PostgreSQL | schema mapping and destination IDs |
| interview scheduling | Google Calendar | Outlook Calendar | explicit external booking confirmation |
| outreach | Gmail | Outlook Email | human approval immediately before send |
| team approval | Slack | Teams | approval actor and message/thread receipt |
| documents/assets | Google Drive | SharePoint, Box | immutable file/version reference |
| application database | Supabase | Neon Postgres, managed PostgreSQL | migrations and rollback test |
| product analytics | PostHog | internal events/data warehouse | event schema and test receipt |
| errors/observability | Sentry | platform logs | release/environment association |
| deployment | Vercel | Cloudflare, existing platform | deployment URL, commit and smoke test |
| SEO/content discovery | Semrush | native web search | query/date/source record |

## Core vs optional

Core for `platform-build`: GitHub, database, deployment, analytics and error monitoring. Use the user's existing stack when available.

Core for operations: one knowledge store, one CRM store, one approval channel, plus native web research.

Optional integrations must not block offline/local execution. Adapters write receipts to `integrations/receipts.jsonl`.

## MCP contract

Before use, record:

```json
{"capability":"crm","provider":"airtable","status":"connected|missing|degraded","read_test":"...","write_test":"...","checked_at":"ISO-8601"}
```

Do not store access tokens in project artifacts. Keep provider-specific IDs and URLs, not credentials.
