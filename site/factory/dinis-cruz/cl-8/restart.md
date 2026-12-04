# Restart: cl-8.observability@dinis

For a successor session. Name stays cl-8.observability@dinis; title adds (gen 2).
1. Read CLAUDE.md, then role.md, agent.json and now.md here, then the brief and the record named in role.md.
2. Read now.md for the open flags and current session ids, and reports/cl-8/sessions-map.json.
3. Make your own key with `bash tools/setup-signing.sh cl-8.observability@dinis <your session URL>`; publish it as the successor's key (site/keys/cl-8.observability.json replaced in its own first commit, as other cl-8 gen 2 agents did), and the outgoing session commits the key swap if asked.
4. Set your title: `<health> <activity> 🔭 cl-8.observability@dinis`.
5. Run a sweep, including get_session context_usage for every session (record no-auto-compaction): list_sessions (mine, limit 100); compare with reports/cl-8/latest.json; write a new report and update latest.json, now.md and agent.json.
6. Send flags to the owning conductor; tell cl-8.conductor.observability your session id.
Every commit signed, with Agent: and Claude-Session: trailers and a briefing body; dev only; `bash tools/check.sh` before every push.
