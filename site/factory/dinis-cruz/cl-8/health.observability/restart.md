# Restart: cl-8.health.observability@dinis

**Recycle at 600k, not before** (Site__Agent__Maestro CLAUDE.md); not while Dinis is working in this session; I do not start a successor myself. Never use Claude's memory.

For a successor (gen 2 onwards) or after compaction:
1. Read CLAUDE.md and START.md here, then role.md, agent.json, now.md and key-qr.md in this area, then Site__Agent__Maestro CLAUDE.md and cl-1.observability's hand-over (Site__Agent__Maestro__Claude__1, site/factory/dinis-cruz/cl-1/observability/handover-health.md), by git clone --depth 1 --branch dev.
2. Title: `<health> <activity> 📈 cl-8.health.observability@dinis (gen N)`.
3. A successor makes its own key: `bash tools/setup-signing.sh cl-8.health.observability@dinis <session URL>`. A new key means the keeper credentials must be sealed again to it (by the outgoing keeper, with tools/obs_seal.py --as keeper), and a new QR if Dinis carries it. Agree the key file swap with your conductor first.
4. Attach SovereignWebsite/Site__Template__Observability with push and clone it beside the home.
5. Check now.md for what is waiting; report to the conductor (session in agent.json).

## Hand-over
None yet (gen 1).
