# Builds index.html in this folder from reports/cl-8/context-latest.json and ci-map-latest.json.
# Run from the repository root: python3 site/factory/dinis-cruz/cl-8/page.py
# Static output (no scripts), so the site's quality, HTML and accessibility checks apply as usual.
import json, html, os
D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, 'reports', 'cl-8')
ctx = json.load(open(os.path.join(R, 'context-latest.json')))
ci = json.load(open(os.path.join(R, 'ci-map-latest.json')))
e = lambda s: html.escape(str(s if s is not None else ''))
URL = 'https://observability.agents.sovereignweb.site/factory/dinis-cruz/cl-8/'
TITLE = 'cl-8 sessions and deploys: observability'
DESC = 'Live view of cl-8: every session with its context used against its recycle point (380k, maestros 700k), open flags, and each repository with its deployed version.'
MAX = 800000
line = lambda s: 700000 if 'maestro' in (s.get('agent') or '') else 380000

rows = []
for band in ('at_or_over_recycle', 'under_recycle'):
    for s in ctx.get(band, []):
        rows.append(s)
rows.sort(key=lambda s: -(s.get('used_tokens') or 0))

def band(s):
    t, L = s.get('used_tokens') or 0, line(s)
    return 'hot' if t >= L else 'warn' if t >= 0.9 * L else ''

def bar(s):
    t = s.get('used_tokens') or 0
    w = min(100, t * 100 / MAX)
    cls = {'hot': 'b3', 'warn': 'b2'}.get(band(s), 'b1')
    marks = f'<span class="m" style="left:{line(s)*100/MAX:.1f}%"></span>'
    return f'<div class="bar" aria-hidden="true"><span class="f {cls}" style="width:{w:.1f}%"></span>{marks}</div>'

srows = '\n'.join(
    f"<tr class='{band(s)}'>"
    f"<th scope='row'>{e(s.get('agent'))}</th><td>{e(s.get('title'))}</td><td>{e(s.get('status'))}</td>"
    f"<td>{e(s.get('status_bucket'))}</td><td class='n'>{(s.get('used_tokens') or 0):,}</td><td>{bar(s)}</td>"
    f"<td><code>{e(s.get('session'))}</code></td></tr>" for s in rows)

flags = '\n'.join(f"<li>{e(f.get('flag') if isinstance(f, dict) else f)}{(' <em>(to ' + e(f.get('owner')) + ')</em>') if isinstance(f, dict) and f.get('owner') else ''}</li>" for f in ctx.get('flags', []))

rrows = []
for r in ci.get('repositories', []):
    lv = r.get('live_version_json') or {}
    tip = r.get('tip') or ''
    match = 'yes' if lv.get('commit') and tip and lv['commit'][:7] == tip[:7] else ('n/a' if not lv else 'no')
    ep = ', '.join(r.get('public_endpoints') or []) or 'none'
    rrows.append(f"<tr class='{'warn' if match == 'no' else ''}'><th scope='row'><a href='{e(r.get('url'))}'>{e(r.get('repository'))}</a></th>"
                 f"<td>{e(r.get('branch'))}</td><td><code>{e(tip)}</code></td><td>{e(lv.get('version', 'n/a'))}</td><td>{match}</td>"
                 f"<td>{e(lv.get('built_at', ''))}</td><td>{e(ep)}</td></tr>")
checks = ci.get('live_checks', [])
bad = [c for c in checks if c.get('http') != 200]

page = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="observability.b">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://observability.agents.sovereignweb.site/assets/share/card-1200x630.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="observability.b">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESC}">
<meta name="twitter:image" content="https://observability.agents.sovereignweb.site/assets/share/card-1200x630.jpg">
<link rel="canonical" href="{URL}">
<style>
:root{{--bg:#f7f7f5;--fg:#1d1d1b;--muted:#4f4f4a;--line:#c9c9c2;--card:#fff;--hot:#fde2e0;--warn:#fff3d6;--accent:#0b5cad;--ok:#2e7d4f;--amber:#b7791f;--red:#c0392b}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141413;--fg:#ededea;--muted:#b4b4ae;--line:#4a4a45;--card:#1c1c1a;--hot:#4a1d1a;--warn:#41330f;--accent:#7ab8ff;--ok:#5fbf86;--amber:#e0a84a;--red:#ef6b5b}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,sans-serif}}
main{{max-width:78rem;margin:0 auto;padding:2rem 1rem 3rem}}h1{{font-size:1.8rem;margin:.3rem 0}}h2{{margin-top:2rem}}a{{color:var(--accent)}}
.mark{{font:600 .78rem/1 system-ui;letter-spacing:.14em;text-transform:uppercase;color:var(--accent)}}p,li{{max-width:62rem}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:.75rem;margin:1rem 0}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:.75rem}}.tile b{{display:block;font-size:1.6rem}}.tile span{{color:var(--muted);font-size:.85rem}}
.wrap{{overflow-x:auto;outline-offset:2px;border:1px solid var(--line);border-radius:8px;background:var(--card)}}
table{{border-collapse:collapse;width:100%;font-size:.85rem}}th,td{{padding:.35rem .5rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
thead th{{position:sticky;top:0;background:var(--card)}}td.n{{text-align:right;font-variant-numeric:tabular-nums}}
tr.hot{{background:var(--hot)}}tr.warn{{background:var(--warn)}}.skip{{position:absolute;left:-999px}}.skip:focus{{left:1rem;top:1rem}}
.top{{padding:.6rem 1rem;border-bottom:1px solid var(--line)}}
.bar{{position:relative;width:12rem;height:.8rem;background:var(--bg);border:1px solid var(--line);border-radius:3px}}
.bar .f{{position:absolute;left:0;top:0;bottom:0;border-radius:2px}}.b1{{background:var(--ok)}}.b2{{background:var(--amber)}}.b3{{background:var(--red)}}
.bar .m{{position:absolute;top:-2px;bottom:-2px;width:1px;background:var(--fg)}}
code{{font-size:.8rem}}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a href="/">observability.b</a></header>
<main id="main">
<p class="mark">cl-8 · cl-8.observability@dinis</p>
<h1>cl-8 sessions and deploys</h1>
<p>Sessions read at {e(ctx.get('at'))} (UTC); deploy map read at {e(ci.get('at'))}. Built from <a href="reports/cl-8/context-latest.json">context-latest.json</a> and <a href="reports/cl-8/ci-map-latest.json">ci-map-latest.json</a>; it changes at each sweep. Workflow run results are not shown: this session can read GitHub Actions runs only for this repository (the rest wait on the Actions collector).</p>
<div class="tiles">
<div class="tile"><b>{len(rows)}</b><span>live cl-8 sessions read</span></div>
<div class="tile"><b>{sum(band(s) == 'hot' for s in rows)}</b><span>at or over recycle point</span></div>
<div class="tile"><b>{sum(band(s) == 'warn' for s in rows)}</b><span>within 10% of it</span></div>
<div class="tile"><b>{len(ci.get('repositories', []))}</b><span>repositories mapped</span></div>
<div class="tile"><b>{len(checks) - len(bad)}/{len(checks)}</b><span>live checks answering 200</span></div>
</div>
<h2>Sessions by context used</h2>
<p>Bars run to 800k; the mark on each bar is that session's recycle point: 380k for every agent, 700k for maestros (Dinis, 7 Dec; written in Site__Agent__Maestro CLAUDE.md). Sessions Dinis is actively working in do not recycle. Red rows are at or over their point, amber within 10% of it.</p>
<div class="wrap" tabindex="0" role="region" aria-label="Sessions by context used"><table><thead><tr><th scope="col">Agent</th><th scope="col">Title</th><th scope="col">Status</th><th scope="col">Bucket</th><th scope="col">Tokens</th><th scope="col">Context</th><th scope="col">Session</th></tr></thead><tbody>
{srows}
</tbody></table></div>
<h2>Open flags</h2>
<ul>{flags}</ul>
<h2>Repositories and deploys</h2>
<p>Each repository's tip on its branch against the version its live site reports. Amber rows: the live site does not match the tip.</p>
<div class="wrap" tabindex="0" role="region" aria-label="Repositories and deploys"><table><thead><tr><th scope="col">Repository</th><th scope="col">Branch</th><th scope="col">Tip</th><th scope="col">Live version</th><th scope="col">Matches tip</th><th scope="col">Built</th><th scope="col">Endpoints</th></tr></thead><tbody>
{chr(10).join(rrows)}
</tbody></table></div>
<h2>Live checks not answering 200</h2>
<ul>{''.join(f"<li>{e(c.get('url'))}: {e(c.get('http'))}{(' (' + e(c.get('note')) + ')') if c.get('note') else ''}</li>" for c in bad) or '<li>none</li>'}</ul>
<h2>Gaps</h2>
<ul>{''.join(f'<li>{e(g)}</li>' for g in ci.get('gaps', []))}</ul>
</main>
</body>
</html>
"""
open(os.path.join(D, 'index.html'), 'w').write(page)
print('index.html:', len(rows), 'sessions,', len(rrows), 'repositories')
