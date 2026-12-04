# Restart: cl-8.observability@dinis

For a successor session.
1. Read CLAUDE.md, then role.md, agent.json and now.md here, then the brief and the record named in role.md.
2. Make your own key with `bash tools/setup-signing.sh cl-8.observability@dinis <your session URL>`; first commit only site/keys/cl-8.observability.json if the name is new to you, else publish as the successor's key per CLAUDE.md.
3. Set your title: `<health> <activity> 🔭 cl-8.observability@dinis`.
4. Run a sweep: list_sessions (mine, limit 100); compare with reports/cl-8/latest.json; write a new report and update latest.json, now.md and agent.json.
5. Send flags to the owning conductor; tell cl-8.conductor.observability your session id.
Every commit signed, with Agent: and Claude-Session: trailers and a briefing body; dev only; `bash tools/check.sh` before every push.
