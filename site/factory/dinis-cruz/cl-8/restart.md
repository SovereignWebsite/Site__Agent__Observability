# Restart: cl-8.observability@dinis

**Recycle point (Dinis, 7 Dec 2026 ~15:16 UTC, written in Site__Agent__Maestro CLAUDE.md; brief Site__Agent__Conductor b566836):** check own get_session context_usage at each turn start; ♻️ and hand-over in this file at 380k (maestros 700k). Sweeps alert at those points. Supersedes 250k, 300k, 340k and 375k wherever they appear below.

**Contact address (Dinis, 2026-12-05T11:47:38Z, event 5f61d70d in session_015gaHdaytd2ZwrCPMEdntuc; signed record Site__Agent__Decisions cdd9047, 2026-12-05__contact-address-and-sites-push):** every public contact link or call to action on any page I build goes to agent@riskmandate.ai, labelled "Contact us" for now. His words: "So the email should go to agent@riskmandate.ai because that's the only address that we currently have monitored and wired. That should actually be captured somewhere as in the top of instructions. For now, could be to contact us." The cl-8 page has no contact link today; if one is added, it uses this address.

For a successor session. Name stays cl-8.observability@dinis; title adds the current generation, e.g. (gen 3).
1. Read CLAUDE.md, then role.md, agent.json and now.md here, then the brief and the record named in role.md.
2. Read now.md for the open flags and current session ids, and reports/cl-8/sessions-map.json.
3. Make your own key with `bash tools/setup-signing.sh cl-8.observability@dinis <your session URL>` (save the written file, then `git checkout` it). Send your full public JSON inline to the outgoing session, which replaces site/keys/cl-8.observability.json with it in one commit signed by its own live key, written as json.dumps(entry, indent=2) plus newline, and must NOT mark its key superseded first. Verify that commit with ssh-keygen (allowed signers from the entry at <commit>^) and that the file equals yours; then commit the outgoing entry under site/keys/retired/cl-8.observability-genN.json, byte for byte except status (retired). This worked with no override line for gen 3 (f4081eb, 5d7fbdb). If the signer check refuses it, stop and tell your conductor. Then tell the outgoing session and your conductor.
4. Set your title: `<health> <activity> 🔭 cl-8.observability@dinis`.
5. Read reports/cl-8/ci-map-latest.json and repeat the CI and deploy map with each sweep (brief: Site__Agent__Conductor 3eca858; clones and live checks only; run state waits on the Actions collector).
6. Run a sweep, including get_session context_usage for every session (record no-auto-compaction): list_sessions (mine, limit 100); compare with reports/cl-8/latest.json; write a new report and update latest.json, now.md and agent.json.
7. Send flags to the owning conductor; tell cl-8.observability.conductor your session id (gen 5 is session_015gaHdcCVfyg5FyA6KZPGQ7 at the time of writing; gen 3 of this agent is session_015gaHde7kUx8dp29Y2KBW6z). Include cl-8.maestro (gen 8 session_015gaHddDA93qgsLf63rJ7Yk) in every sweep.
Every commit signed, with Agent: and Claude-Session: trailers and a briefing body; dev only; `bash tools/check.sh` before every push.

## Hand-over from gen 3 (2026-12-05T11:02Z)
Gen 3, session_015gaHde7kUx8dp29Y2KBW6z, ♻️ at about 402k (recycle line 375k, record 2026-12-04__recycle-at-375k, Site__Agent__Decisions 89a0a4f; its scope for other agents is still open with Dinis). Started by cl-8.maestro gen 9 (root, session_015gaHdea23VXAc4HqXZWMDB) on conductor gen 6's brief.

Current ids: conductor cl-8.observability.conductor gen 6 session_015gaHdeEmuoeSh6puLbJf6P; cl-8.decisions gen 9 session_015gaHdbXvx4D3ULnRGooFWu; cl-8.maestro gen 9 session_015gaHdea23VXAc4HqXZWMDB; sibling cl-8.reporter gen 2 session_015gaHdbqj1wc2TQpTRMjUJG (area ../reporter/, do not touch). Ids change often: check list_sessions before messaging; several sends to retired decisions sessions failed as inactive.

Key steps for gen 4: make your key (step 3) and send your full public JSON inline to gen 3; gen 3 replaces site/keys/cl-8.observability.json in one commit signed by its key, without superseding first (as f4081eb). Verify it with ssh-keygen against the entry at <commit>^, then retire gen 3's entry as site/keys/retired/cl-8.observability-gen3.json, byte for byte except status.

What exists now:
- Page https://observability.agents.sovereignweb.site/factory/dinis-cruz/cl-8/ (index.html, built by page.py from reports/cl-8/context-latest.json and ci-map-latest.json). Rebuild after every sweep: python3 site/factory/dinis-cruz/cl-8/page.py. Dinis asked for it; keep it current.
- Latest context sweep 21:36Z on 4 Dec (latest.json, context-latest.json): 43 live, 10 over 300k, 3 over 375k. Stale now; run a fresh one first.
- CI map 13:08Z on 4 Dec (ci-map-latest.json): no change since 11:33Z.
- GitHub Actions for this repository ARE readable from a session attached to it (gh api repos/SovereignWebsite/Site__Agent__Observability/actions/runs). Other repositories' runs are not.

Lessons:
- tools/check.sh passes axe locally where CI fails: the scrollable-region-focusable rule on wide tables (fixed in 291fb4b with tabindex 0, role region, aria-label). After each push check the Pages run with gh api, not only check.sh.
- Keys: rule 2026-12-05 maestro-holds-all-keys (Site__Agent__Maestro 34b9818). Gen 3 held no keys beyond its own signing key; answered "none".

Open items:
1. Answered: recycle at 380k for every agent, 700k for maestros (Dinis, 7 Dec ~15:16 UTC; Site__Agent__Maestro CLAUDE.md; brief b566836). Sessions Dinis is actively working in do not recycle.
2. Flags from 21:36Z (via conductor gen 6 to decisions gen 9): three sessions over 375k (maestro gen 8, services.critic gen 1, services.examples gen 1); aws.iam gen 4 titled ⚫ but not archived; titles outside v4.1.
3. Run results for other repositories wait on the Actions collector (cl-8.github).
4. Signers failures on Site__Agent__Factory: IaC team/keys.json still lists cl-8.factory gen 1 as active (item 11, with Dinis).
