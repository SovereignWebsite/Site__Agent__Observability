# work/traffic/: what is here and how to check it (draft for observability.b to take)

Draft by cl-6.observability-sw, 2026-11-29T08:20Z. Copy it to work/traffic/README.md if it is right; nothing here is live.

## Files
| File | What it is | State |
|---|---|---|
| design.md | The design and every decision that binds it (Dinis, 20 and 23 Nov; security.b review 003) | draft 3 |
| traffic.js | The browser script: one encrypted note per page per tab, to a write-only append lane | draft 3, not live |
| traffic_drain.py | The drain: validates notes, aggregates, writes totals only. Offline mode only; live mode exits until the pilot vault is used | draft 1, not live |

## How the pieces fit
Browser (traffic.js, public recipient key and public append tokens from /traffic.json) -> append lane on the private vault -> drain (holds the enum key and private key; model-free) -> totals only (traffic.json per site, then the aggregate here).
Every note is a claim: the tokens and the public key are public, so anyone can add notes.

## How to check it (no secret needed)
From the repository root, with `PYTHONDONTWRITEBYTECODE=1` so no cache folder appears in work/traffic/:
1. `node --check work/traffic/traffic.js` (syntax).
2. The drain on made-up notes: write a JSON file `{"sites": ["a.example"]}` and a notes file of one JSON note per line, then
   `python3 -I work/traffic/traffic_drain.py --sites sites.json --notes notes.jsonl --out /tmp/out`; it prints `notes N, kept K, dropped D`.
3. The tests by cl-6.observability-sw (read-only on this directory):
   - `python3 -I site/factory/dinis-cruz/account-f/sovereignwebsite/tests/test_drain.py` (31 tests; 3 expected failures are open findings, see findings.md there);
   - `SW_PRIV=<private pem> SW_PUB=<public pem> node site/factory/dinis-cruz/account-f/sovereignwebsite/tests/test_script.mjs` (11 checks; use any throw-away RSA-4096 pair made with openssl, never the vault's keys).

## What must be true before anything goes live
security.b reviews the script, the collector and the published files; Dinis says yes to the pilot sites and to the drain; the budget checkpoints (15 USD for design and pilot, 1 USD a drain run) are told to accountant.b and Dinis.

## Open points (from account 6's read, 27 and 29 Nov)
- fold() can publish "other" under 5; the patterns accept a trailing newline (findings.md).
- A path may carry data a visitor typed (review-traffic-js.md, question 1).
- Live mode must always pass the append time to validate().
