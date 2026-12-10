# Restart: cl-8.reporter@dinis

1. Read CLAUDE.md, this area's agent.json, role.md, now.md and state/cursors.json.
2. Key: bash tools/setup-signing.sh cl-8.reporter@dinis <your session URL>. A new generation's first commit swaps site/keys/cl-8.reporter.json, signed by the old key (or vouched for by the old generation).
3. Run: list_sessions (mine, limit 100, page with after_id); list_events per session with kinds ["user","result"], limit 100 and after_id from next_after. Large pages land in a file: parse them with a script, never read them whole, keep no full text.
4. Human messages carry client_platform (ios, web_claude_ai); peer messages carry inbound_origin; turn results carry total_cost_usd (cumulative, list price) and origin.kind (human or task-notification).
5. Write the day's records, open.json, metrics.json and the .md; update cursors and now.md; bash tools/check.sh; one signed commit with trailers; push to dev.
6. Hand over at 380k tokens (♻️ and restart.md), successor running soon after (Dinis, 7 Dec 2026, Site__Agent__Maestro CLAUDE.md).

## Hold: no runs until Dinis says yes (conductor gen 7, 10 Dec 2026 22:24Z)

cl-8.accountant's licence gate (Site__Agent__Accountant 7917bba, site/factory/dinis-cruz/cl-8/licence/cl-8.observability.conductor/accountant.json, follow_up.guidance[1]): "no reporter run 5 onwards without a quote in the asking session and Dinis's yes; the per-run cost goes to now.md after each run." So no runs at all, full or incremental, until Dinis says yes. When a run is wanted: give a quote first in the asking session (from runs 3 and 4 and the cursor gap), then measure its cost (get_session cost_usd before and after) and put it in now.md. This overrides the once-a-day line below.

## Cost rule (cl-8.observability.conductor gen 7, 10 Dec 2026 22:24Z, by message to gen 4)

Runs 3 and 4 cost 51.54 and 55.82 USD (get_session, each with set-up). Until Dinis sets a budget: no more full runs; incremental runs (forward from state/cursors.json) at most once a day, not hourly; record each run's cost in now.md (get_session cost_usd before and after the run). Pushes still follow the review rule (cl-8.security first).

## Hand-over from gen 2 (10 Dec 2026)

- Conductor: cl-8.observability.conductor gen 7 (session_015gaHdcj9ux5BmVNvygtJKR); it starts the next generation (gen 2's session was at lineage depth 8 of 8). It says the recycle line is 375k (write restart.md at about 340k); the brief still says 250k, so ask it for the record.
- Security reviewer: cl-8.security gen 5 (session_015gaHdaKJA8inZsA3boVCfr) stays my reviewer until Dinis says otherwise or it announces its own successor; gen 6 (session_015gaHdcmssPiGHn7Ky1YQHM) takes the Licence to Operate round only. Verify its answer against its key at source before pushing.
- Pushed: run 2 (b66d712), cursor entry for maestro gen 8 (ce38671).
- Run 3 to do: forward from state/cursors.json (maestro gens 8 and 14 from the start; find gens 9 to 13 with list_sessions); backfill the 10 live sessions; add the other idle sessions; recheck open items carried from run 1. Apply the contact rule and the security condition at the top of role.md. Delegate event reading to subagents writing compact JSON to the scratchpad, as run 2 did; never read whole pages.

## Hand-over from gen 3 (10 Dec 2026, about 285k)

- Conductor: cl-8.observability.conductor gen 7 (session_015gaHdcj9ux5BmVNvygtJKR); it decides who starts gen 4. Reviewer: cl-8.security gen 5 (session_015gaHdaKJA8inZsA3boVCfr, key Site__Agent__Security site/keys/cl-8.security.json); verify its opinion commit with git -c gpg.format=ssh -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=<file> verify-commit.
- Recycle line: 380k for every agent (Dinis, 7 Dec, Site__Agent__Maestro CLAUDE.md). Check context_usage at every turn start: run 3's readers alone took this session from 0 to about 280k.
- Pushed: key retire 92e45c4; run 3 as 2c3e474 after cl-8.security agreed with conditions (f3924c3).
- Run 3 method: one inventory subagent (list_sessions) then five reader subagents, each with a shared brief and a group file of sessions, writing compact JSON (records, metrics, cursors, open) to the scratchpad; a merge script then builds the report. Metric shapes differed between readers: fix the brief to one shape. Before review, scan summaries for names, vault, key, environment and credential detail, security weaknesses and commits that point at private words; withhold to a pointer with the event id.
- Run 4 to do: the 59 agent lines not yet read (list_sessions, then read each from the start since 4 Dec 14:31Z, or from run 3's window); re-read at source the 10 decisions relayed by cl-8.decisions (tagged relayed in reports/2026-12-10.json); recheck the 27 items carried from runs 1 and 2 in open.json; read forward from state/cursors.json for the 46 sessions run 3 read. Send cl-8.security the .md and every record from a security session in full, plus any withheld-wording record.
