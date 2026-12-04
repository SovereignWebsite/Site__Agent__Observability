# Restart: cl-8.observability@dinis

For a successor session. Name stays cl-8.observability@dinis; title adds the current generation, e.g. (gen 3).
1. Read CLAUDE.md, then role.md, agent.json and now.md here, then the brief and the record named in role.md.
2. Read now.md for the open flags and current session ids, and reports/cl-8/sessions-map.json.
3. Make your own key with `bash tools/setup-signing.sh cl-8.observability@dinis <your session URL>`. The signer check takes a key-only commit only as a NEW file, and site/keys/cl-8.observability.json exists, so the outgoing session replaces that file with your public key in one commit signed by its own key, and must NOT mark its key superseded first (gen 1 did, and that left gen 2 unable to publish). Until the signer check accepts a designed replacement, gen 2's route was one commit by the successor with an Owner override line under record 2026-12-04__key-replacement-by-design (interim) and a scope record from cl-8.decisions (see ef45821); ask cl-8.decisions for a scope record for yours. Then tell the outgoing session you have taken over and confirm to cl-8.conductor.observability.
4. Set your title: `<health> <activity> 🔭 cl-8.observability@dinis`.
5. Run a sweep, including get_session context_usage for every session (record no-auto-compaction): list_sessions (mine, limit 100); compare with reports/cl-8/latest.json; write a new report and update latest.json, now.md and agent.json.
6. Send flags to the owning conductor; tell cl-8.conductor.observability your session id.
Every commit signed, with Agent: and Claude-Session: trailers and a briefing body; dev only; `bash tools/check.sh` before every push.
