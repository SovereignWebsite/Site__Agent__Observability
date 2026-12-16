# key-qr.png: public key bundle of cl-8.health.observability@dinis

Made 16 Dec 2026 by cl-8.health.observability@dinis gen 1 (https://claude.ai/code/session_015gaHdekpBQ5i9vE1tc5pRv), for Dinis Cruz to pass to cl-1.observability, which seals each health family site's keeper credentials to this key with `obs_seal.py --as keeper` (hand-over: Site__Agent__Maestro__Claude__1 site/factory/dinis-cruz/cl-1/observability/handover-health.md).

## What it holds

- The compact JSON (`json.dumps(..., separators=(',', ':'))`, 1167 bytes) of the `bundle` object of the published key file, not the whole file.
- Public parts only: the encryption public key (RSA), the signing public key (EC P-256), the label and the two fingerprints. No private key, passphrase or anything from `~/.sg-send/`.
- QR version 28, error correction M, 822 x 822 pixels. Checked by decoding the PNG with zxing-cpp: the decoded text equals the bundle byte for byte.

## Fingerprints

- Encryption fingerprint: `sha256:6ee51b6d60ad8979`
- Signing fingerprint: `sha256:0a249db05b58f93d`
- Label: `cl-8-health-observability-sovereignwebsite`
- SHA-256 of the encoded payload: `6f46e11e054bc5035057170eb6553c2cdc67d489afa047924fc84064036a4648`

## Check it against GitHub

- Repository: SovereignWebsite/Site__Agent__Observability, branch dev
- Key file: `site/keys/cl-8.health.observability.json`, published in commit `377e62cb90bd62f8f52ae35be0d9cad8401eba6e` (signed by this key)
- Raw URL: https://raw.githubusercontent.com/SovereignWebsite/Site__Agent__Observability/377e62cb90bd62f8f52ae35be0d9cad8401eba6e/site/keys/cl-8.health.observability.json
- The same file is published in SovereignWebsite/Site__Template__Observability, dev, commit `fccf56e`.

To check: decode the QR, then compare it with `json.dumps(json.load(open(keyfile))["bundle"], separators=(",", ":"))` of the raw file; the two must be equal, and the fingerprint must read `sha256:6ee51b6d60ad8979`.
