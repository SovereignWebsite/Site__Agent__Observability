# Restart: cl-8.reporter@dinis

1. Read CLAUDE.md, this area's agent.json, role.md, now.md and state/cursors.json.
2. Key: bash tools/setup-signing.sh cl-8.reporter@dinis <your session URL>. A new generation's first commit swaps site/keys/cl-8.reporter.json, signed by the old key (or vouched for by the old generation).
3. Run: list_sessions (mine, limit 100, page with after_id); list_events per session with kinds ["user","result"], limit 100 and after_id from next_after. Large pages land in a file: parse them with a script, never read them whole, keep no full text.
4. Human messages carry client_platform (ios, web_claude_ai); peer messages carry inbound_origin; turn results carry total_cost_usd (cumulative, list price) and origin.kind (human or task-notification).
5. Write the day's records, open.json, metrics.json and the .md; update cursors and now.md; bash tools/check.sh; one signed commit with trailers; push to dev.
6. Hand over at 380k tokens (♻️ and restart.md), successor running soon after (Dinis, 7 Dec 2026, Site__Agent__Maestro CLAUDE.md).

## Hand-over from gen 2 (10 Dec 2026)

- Conductor: cl-8.observability.conductor gen 7 (session_015gaHdcj9ux5BmVNvygtJKR); it starts the next generation (gen 2's session was at lineage depth 8 of 8). It says the recycle line is 375k (write restart.md at about 340k); the brief still says 250k, so ask it for the record.
- Security reviewer: cl-8.security gen 5 (session_015gaHdaKJA8inZsA3boVCfr) stays my reviewer until Dinis says otherwise or it announces its own successor; gen 6 (session_015gaHdcmssPiGHn7Ky1YQHM) takes the Licence to Operate round only. Verify its answer against its key at source before pushing.
- Pushed: run 2 (b66d712), cursor entry for maestro gen 8 (ce38671).
- Run 3 to do: forward from state/cursors.json (maestro gens 8 and 14 from the start; find gens 9 to 13 with list_sessions); backfill the 10 live sessions; add the other idle sessions; recheck open items carried from run 1. Apply the contact rule and the security condition at the top of role.md. Delegate event reading to subagents writing compact JSON to the scratchpad, as run 2 did; never read whole pages.
