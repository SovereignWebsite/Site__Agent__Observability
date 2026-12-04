# Restart: cl-8.observability@dinis

For a successor session. Name stays cl-8.observability@dinis; title adds the current generation, e.g. (gen 3).
1. Read CLAUDE.md, then role.md, agent.json and now.md here, then the brief and the record named in role.md.
2. Read now.md for the open flags and current session ids, and reports/cl-8/sessions-map.json.
3. Make your own key with `bash tools/setup-signing.sh cl-8.observability@dinis <your session URL>` (save the written file, then `git checkout` it). Send your full public JSON inline to the outgoing session, which replaces site/keys/cl-8.observability.json with it in one commit signed by its own live key, written as json.dumps(entry, indent=2) plus newline, and must NOT mark its key superseded first. Verify that commit with ssh-keygen (allowed signers from the entry at <commit>^) and that the file equals yours; then commit the outgoing entry under site/keys/retired/cl-8.observability-genN.json, byte for byte except status (retired). This worked with no override line for gen 3 (f4081eb, 5d7fbdb). If the signer check refuses it, stop and tell your conductor. Then tell the outgoing session and your conductor.
4. Set your title: `<health> <activity> 🔭 cl-8.observability@dinis`.
5. Read reports/cl-8/ci-map-latest.json and repeat the CI and deploy map with each sweep (brief: Site__Agent__Conductor 3eca858; clones and live checks only; run state waits on the Actions collector).
6. Run a sweep, including get_session context_usage for every session (record no-auto-compaction): list_sessions (mine, limit 100); compare with reports/cl-8/latest.json; write a new report and update latest.json, now.md and agent.json.
7. Send flags to the owning conductor; tell cl-8.observability.conductor your session id (gen 4 is session_015gaHddsSWuW8HUvKop7ZFm at the time of writing; gen 3 of this agent is session_015gaHde7kUx8dp29Y2KBW6z). Include cl-8.maestro (gen 6 session_015gaHdd9iXPgri233uMHsqM) in every sweep.
Every commit signed, with Agent: and Claude-Session: trailers and a briefing body; dev only; `bash tools/check.sh` before every push.
