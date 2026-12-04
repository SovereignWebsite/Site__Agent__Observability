# Restart: cl-8.reporter@dinis

1. Read CLAUDE.md, this area's agent.json, role.md, now.md and state/cursors.json.
2. Key: bash tools/setup-signing.sh cl-8.reporter@dinis <your session URL>. A new generation's first commit swaps site/keys/cl-8.reporter.json, signed by the old key (or vouched for by the old generation).
3. Run: list_sessions (mine, limit 100, page with after_id); list_events per session with kinds ["user","result"], limit 100 and after_id from next_after. Large pages land in a file: parse them with a script, never read them whole, keep no full text.
4. Human messages carry client_platform (ios, web_claude_ai); peer messages carry inbound_origin; turn results carry total_cost_usd (cumulative, list price) and origin.kind (human or task-notification).
5. Write the day's records, open.json, metrics.json and the .md; update cursors and now.md; bash tools/check.sh; one signed commit with trailers; push to dev.
6. Hand over at 250k tokens (♻️), recycled by 300k.
