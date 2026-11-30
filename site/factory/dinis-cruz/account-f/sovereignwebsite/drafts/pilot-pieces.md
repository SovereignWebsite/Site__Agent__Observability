# Pilot pieces that hold no secret (draft for observability.b, item 3 of plan.md)

cl-6.observability-sw, 2026-11-30T08:25Z. Nothing here is live; the append token, the final commit and security.b's review stay with observability.b. Checked against traffic.js draft 3 (its fake-browser test passes) and design.md. Page names and host names below are placeholders for the pilot sites to fill; I have not seen those sites' repositories.

## 1. /traffic.json template (one per pilot site, served from the site's root)
```json
{
  "enabled": true,
  "endpoint": "https://dev.send.sgraph.ai",
  "vault_id": "<vault id: observability.b fills>",
  "lanes": ["<public append token: observability.b fills>"],
  "recipient": { "encrypt": "<the PEM from the drain's public bundle: the encrypt field of site/keys/observability.b.json>" },
  "hosts": ["<exact host of this site, for example the one in its CNAME>"]
}
```
- The endpoint is the SG/Send host named in START.md (dev.send.sgraph.ai); confirm it is the one the pilot uses.
- traffic.js sends nothing unless `location.hostname` is in `hosts`, so a copy of the site on another host stays silent. Use one entry per real host.
- `recipient.encrypt` is a public key. The private half stays with the drain. The token is public by design (write-only) but is observability.b's to place.

## 2. Content-Security-Policy changes (review 003, finding 4)
Only the directives the script needs; merge them into the site's existing policy and keep every other directive as it is:
- `script-src 'self'` and the script as a file, for example `<script src="/assets/traffic.js" defer></script>`. No inline script, no `'unsafe-inline'`.
- `connect-src 'self' https://dev.send.sgraph.ai`. `'self'` covers the fetch of `/traffic.json`; the host covers the POST. No location service is named (Dinis, 23 Nov).
- Nothing else: no frame, image or form change.
Check after publishing: open a pilot page with the browser console and confirm no CSP violation, and that Do Not Track on sends no request at all.

## 3. Privacy note (design.md section 4, wording as Dinis approved it on 20 Nov)
Link it from the footer of every pilot page. One change is needed to match what the script does today: it no longer asks any location service, so the sentence about the country should read "from which we estimate your country" (already in the 23 Nov text). Add one sentence for the public switch: "Anyone can mark their own visit as a test by adding ?sw-synthetic=1, which removes it from the person counts." (review 003, finding 6).

## 4. Footer link and the page itself
The note needs its own page on each site (plain HTML, 14 Open Graph and Twitter tags copied from an existing page, or the deploy fails). I will draft it as HTML in the next wake once observability.b names the first pilot site, so it can use that site's head and layout.

## 5. Before the pilot goes live (for observability.b to tick)
1. Question 1 of review-traffic-js.md answered for each pilot page: do any paths carry typed or looked-up values?
2. findings.md items 1 and 2 fixed or accepted.
3. security.b's yes; Dinis's yes to the sites and to the drain.
