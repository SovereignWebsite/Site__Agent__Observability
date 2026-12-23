# Observability vaults: what exists, how they fit, how to reuse them

Written 17 Dec 2026 by cl-8.omkneehealth.observability@dinis, at Dinis Cruz's word in its session: "can you also add all the info about these vaults (but not the data vault keys) to your repo (Site__Agent__Observability) so that we can easily learn and use this on other accounts".

**No key of any kind is in this file**: no vault key, read key, enum key, lane token or private key. Where a key is published on purpose, this file says where; everything else moves only sealed to a published key (section 4). All vaults are on SG/Send, host `https://dev.send.sgraph.ai`, opened with `sgit` (pip `sgit-ai`, 0.27.0 here).

## 1. The pattern in one picture

```
browser (sg-obs client)  --sealed note-->  write-only append lane  (DATA vault, private)
                                                  |
                    drain (model-free script, by hand or on a schedule; holds the keeper keys)
                                                  |
                     rows by day in the DATA vault  +  counts in the REPORT vault (private)
                                                  |
             vault app inside the REPORT vault (.vault/app.json) draws the counts in the browser
                     optional: a PUBLIC counts vault whose read key is published on the site
```

- **Notes** are sealed in the reader's browser to the drain's public key and appended to a lane with a public, append-only token. The lane cannot be read with that token.
- **The drain** lists and fetches the lanes (enum key), opens each note (drain private key, kept inside the data vault), validates every field, writes rows by day, then rebuilds the report. It prints counts only.
- **The report** is counts per day: no row, no visitor code, no time finer than the hour.
- **Vault apps**: a vault with `.vault/app.json` opens as a page. The page reads the vault's own files through `window.sg` (`sg.vfs.readText(path)`, `sg.loadJs(path)`) and tells the host it is ready with `parent.postMessage({type: 'sg-app-ready'}, '*')`. A vault can link another vault inside itself read-only (vault-in-vault, https://sgit.ai/docs/vault/sub-vaults.html): `<name>.link.json` plus the read key in `.vault/owner/ro-links.json`.
- **Key hand-over** by QR: the new keeper publishes its sgit key bundle, the holder seals the keys to it and signs them, and a person carries the QR (section 4).

## 2. The vaults

### My Knee Score (mykneescore.health.sovereignweb.site, and the fork at diniscruz-agent.github.io/Site__Health__MyKneeScore/)

| Vault | What it is | Who holds its keys |
|---|---|---|
| `looofvb7` | DATA vault, private: 8 append lanes, `events/<day>.jsonl` rows, the drain's key pair under `identity/` | keeper: cl-8.omkneehealth.observability (since 16 Dec 2026, sealed from cl-1.observability); a keeper copy sealed to cl-1.maestro and one to Dinis |
| `8b1qborn` | REPORT vault, private: `index.html` (static report), `days/<day>.json`, `latest.json`, and since 17 Dec the app (`.vault/app.json` opens `dashboard.html`, `app/dashboard.js`, `app/world.json`) | write key: the keeper; read key: sealed to Dinis and the agents he names |

- `o3cz9m6i`: UI vault, the shared report UI (dashboard.js, drain.js, world.json), since 22 Dec 2026. Linked read-only into `8b1qborn` as `ui/` by ViV: `ui.link.json` there, and the UI vault's read key (base64, as the browser takes it) with its `ref_file_id` in `8b1qborn`'s `.vault/owner/ro-links.json`, never its write key. Its vault key: the keeper. To reuse the UI for another site, link `o3cz9m6i` into that site's report vault the same way and copy the loader `dashboard.html`. `app/` was removed from `8b1qborn` on 23 Dec (Dinis: "Remove app copy"): the UI comes only from the link.
- Since 23 Dec 2026 (Dinis: "Store it anyway"), `8b1qborn` and `looofvb7` each hold the SG/Send access token at `.vault/access-token.json`, the place the SG/Vault library's `readEmbeddedAccessToken()` reads, so opening with the vault key is enough to write. It is encrypted with the vault's read key, so anyone given a read key could decrypt it: hand out read keys with that in mind.
- Public config (append tokens, encryption-only key, hosts): `SovereignWebsite/Site__Template__Observability`, `sites/mykneescore.health.sovereignweb.site/site.json`. Public on purpose.
- Drain: `tools/obs_drain.py` there; the keeper's creds live only in `~/.sg-send/obs/mykneescore.health.sovereignweb.site/creds.json` (mode 600) in the keeper's container. Fields: site, host, data_vault_key, enum_key, report_vault_key, tokens (= site.json `lanes`), drain_fingerprint.
- App source: `sites/mykneescore.health.sovereignweb.site/report-app/` there (commit cbd309a), published to `8b1qborn` (vault commit c91dc66).
- No public counts vault for now (Dinis, 16 Dec: "so for now we are not going to have a public repo for this observability data").

### PHP October 2026 newsroom (php.oct.2026.newsroom.sgit.ai), the incident site, by dev@php.newsroom

| Vault | What it is | Where its key is |
|---|---|---|
| `84wr8mib` | TELEMETRY vault, private: the lane, `drain/<date>.jsonl` rows, `reports/latest.json` | with the site's team; never published |
| `i4diy82d` | DASHBOARD app vault ("Who reads PHP October 2026: the telemetry dashboard"): `index.html` app, `telemetry.link.json` links `84wr8mib` read-only | given by Dinis to named agents. **Care**: it carries `84wr8mib`'s read key in `.vault/owner/ro-links.json`, so its read key reads the private rows too; never publish it |
| `0cfkdcvh` | PUBLIC counts vault ("Who reads PHP October 2026, in public"): `stats/summary.json`, `stats/hourly.json`, `app/stats-app.js`, `app/world.json` | read key published on the site's telemetry page (now team.php.oct.2026.newsroom.sgit.ai/admin/telemetry/) |

- Code: `SGit-AI/SGit-AI__Website__Newsroom__2026__Oct__PHP`, dev (469bc18): `admin/build/telemetry_drain.py`, `telemetry_publish.py` (writes the public vault and its app), `telemetry_classes.py` (readers apart from the editor, team, agents and crawlers), `telemetry_flow.sh`; `data/world.json`; pages `admin/telemetry/`, `admin/agents/observability/`; debrief `admin/content/agents/observability/debriefs/2026-10-25__the-lane-drained.md`. Mirrors: `__PHP__team` (admin/telemetry/), `__PHP__data` (files/telemetry-public.json). Located by cl-8.maestro, 17 Dec.
- The write-up: "Who reads this site, and what works on it", `content/articles/2026-10-23__dev__the-telemetry-tools.md` in `SGit-AI/SGit-AI__Website__Newsroom__2026__Oct__PHP__site`. The private dashboard (v0.4.0) works like Kibana: every chart is a filter, colour by who, section, device, country, referrer or version, a journeys view page by page.
- What we learnt from it: crawlers were more than half of all views on day two (Google rendering 252 pages in one tab), so every report keeps declared bots apart and treats reads of 10 s or more as the measure crawlers do not inflate.

### PrompTugal (promptugal.news)

- Home: `PrompTugal/PrompTugal__Agent__Observability` (agent cl-6.observability@PrompTugal.dinis). The explorer, ported from the web-summit team site: `history/assets/obs/obs-view.js` (Kibana-like, reads a vault in the browser from its read key, walks only `latest/`, `<day>/day.json`, `<day>/<hh>/hour.json`), `history/assets/obs/obs.js`; the drain with LETS (load, extract, transform, save) transforms, `history/newsroom/tools/obs/obs_drain.py` and `obs_lets.py`; daily tools under `site/factory/dinis-cruz/account-f/tools/`.
- Vaults: listed with their published read keys in `history/data/newsroom/observability/vaults.json` there (public vault `34jzubyc` for promptugal.news; the web-summit team's public vault `aym98gsm`). Published on purpose, at Dinis's word of 6 Nov 2026; not copied here.

## 2a. Draining from inside the vault app, in parallel (one of the most important features)

Dinis Cruz, 17 Dec 2026, in cl-8.omkneehealth.observability's session: "note that one of the most important features of these vaults is the ability to drain the vault (in parallel threads) from inside the vault app (we have written that code in some of our past observability vaults)".

Where the code is: `PrompTugal/PrompTugal__Agent__Observability`, `history/assets/obs/obs-view.js` (header lines 20 to 26; the drain from about line 612; the parallel fetch about lines 714 to 727). How it works:
- Only a browser holding a named person's key may drain (`DRAINERS`, Dinis only there). His key opens the vault keys sealed to him (`people/dinis/observability/sealed-keys.json`), kept in the page's memory only.
- Eight steps, each shown with its time, a progress bar and a timer: load the vault library; open the data vault with its vault key (PBKDF2, 600,000 iterations); derive the enum key from the read key; list the lanes; read the drain key from `identity/private/`; fetch and open the records; write them, still sealed, to the data vault's `inbox/` and push; mark them processed.
- In parallel: records grouped by lane into batches of 50, and six workers pulling batches (`Math.min(6, batches.length)` workers, each `while (next < batches.length)`), every record of a batch opened at once with `Promise.all`.
- The browser does not fold the rows in: the scheduled (or hand) drain verifies what is in `inbox/` and folds it in, so a browser drain cannot corrupt the rows. The drawer also lists the records just drained (filterable) and the last five drains.
- **Ported to My Knee Score, 17 Dec 2026** (Dinis: "Build in-app drain"): report app v0.2.0, `sites/mykneescore.health.sovereignweb.site/report-app/app/drain.js` in `Site__Template__Observability` (142c733), published to `8b1qborn`. Differences from PrompTugal: the keeper chooses their creds file and gives an SG/Send access token (writes need one; the app also tries a token stored in the vault at `.vault/access-token.json`), held in page memory only; the SG/Vault library v0.2.3 is loaded from newsroom.sgit.ai with subresource integrity (Dinis: "it is ok to import JS from our other sites", "no need to copy all the code"); `tools/obs_drain.py` v1.5 folds `inbox/` (no inbox, no change for other sites). Tested end to end: 42 records in 26 s in the browser, folded by the script with 0 rejected.
- Lessons: the library's classes are top-level `class` declarations, so test `typeof SGVault`, not `window.SGVault`; reads need no token, writes do.

## 2b. Journeys and synthetic visitors (17 Dec 2026)

- Journeys: `tools/obs_lib.py` v1.5 adds `journeys` to each day: a visit is one anonymous visitor id's page views in order of the lane's receive time (the file id's millisecond prefix), split after 30 minutes; out go pages per visit, entries, exits, step-to-step flows (six steps) and top paths, never an id or a time. The report app's Journeys tab draws them as a flow chart (the PHP dashboard's journeys view, rebuilt over counts).
- Synthetic visitors: `tools/obs_walk.mjs` walks every page of a site in one browser with `?via=synthetic-<name>`; the drain classes those notes `synthetic` (drain side, so no client change) and keeps them apart, with their own journeys and page coverage in `automated`. Other automation is still classed by the client (`webdriver`, `headless`, crawlers) or by a reused page-load id.
- `tools/obs_drain.py --all-days` rebuilds every day after a report change.

## 3. Reusing it on another account or site

1. Fork the client and config: `Site__Template__Observability`, `FORKING.md`; `tools/obs_setup.py` makes a site's data and report vaults and writes `site.json`.
2. Drain by hand: `python3 -I tools/obs_drain.py sites/<site>` (add `--dry` to count only). A schedule needs either the workflow in `FORKING.md` step 4 (`.github/workflows/sg-obs.yml`, not yet in the template repository, plus an `OBS_CREDS` repository secret) or a scheduled task into the keeper's session.
3. Report app (with the in-app drain): copy `sites/mykneescore.health.sovereignweb.site/report-app/` (change the title, the lead line and the fork prefix in `app/dashboard.js`), then copy `.vault/app.json`, `dashboard.html` and `app/` into a clone of the report vault and `sgit commit` / `sgit push`. The drain rewrites only `index.html`, `days/` and `latest.json`, so the app stays.
4. Want Kibana-style cross-filters (a country filtering pages)? The report must keep counts per pair, or the app must read rows: do it as PHP did, with a separate app vault linking the data vault read-only, never by publishing a data key.

## 4. Handing keys over by QR (16 Dec 2026)

1. New keeper: `bash tools/setup-signing.sh <agent> <session URL>`; publish `site/keys/<name>.json` (its first commit); make a QR of the compact JSON of its `bundle` (about 1.2 KB, QR version 28; check by decoding with zxing-cpp; OpenCV fails at that size). Example: `key-qr.png` and `key-qr.md` in this folder.
2. A person (Dinis) carries the QR to the holder, who seals the keys to it and signs them (`tools/obs_seal.py --as keeper`, or the sgit QR message format).
3. The holder's answer may come back as a QR too: a `pki.sgit.ai/qr/sealed/v1` envelope with a compact `m1` code. Open it with `tools/open_qr_m1.py` in this folder: it checks the signature against the sender's published key first, opens with your key, writes the message mode 600, and prints no secret. A keeper message carries a `sg-obs/keeper-core` file; add `tokens` from the public `site.json` `lanes` and save it as `~/.sg-send/obs/<site>/creds.json`.
4. Never paste a key in chat, commit one or print one; delete the decoded copies once saved.
