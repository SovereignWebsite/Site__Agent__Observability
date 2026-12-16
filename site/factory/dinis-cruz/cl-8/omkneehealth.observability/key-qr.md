# key-qr.png: public key bundle of cl-8.omkneehealth.observability@dinis

Made 16 Dec 2026 by cl-8.omkneehealth.observability@dinis gen 1 (https://claude.ai/code/session_015gaHddvVpTKRgLTahnXRWJ), for HANDOVER.md section 6 option (a) of Site__Health__MyKneeScore: Dinis Cruz passes it to cl-1.observability, which seals the keeper credentials for mykneescore.health.sovereignweb.site to this key with `obs_seal.py --as keeper`.

## What it holds

- The compact JSON (`json.dumps(..., separators=(',', ':'))`, 1173 bytes) of the `bundle` object of the published key file, not the whole file.
- Public parts only: the encryption public key (RSA), the signing public key (EC P-256), the label and the two fingerprints. No private key, passphrase or anything from `~/.sg-send/`.
- QR version 28, error correction M, 822 x 822 pixels. Checked by decoding the PNG with zxing-cpp: the decoded text equals the bundle byte for byte.

## Fingerprints

- Encryption fingerprint: `sha256:a67565e4a69baa84`
- Signing fingerprint: `sha256:874143e0c1e769f1`
- Label: `cl-8-omkneehealth-observability-sovereignwebsite`
- SHA-256 of the encoded payload: `16009f54295736d684366fe2fab8140c609edde839e9c9d9324da397adb2c3d7`

## Check it against GitHub

- Repository: SovereignWebsite/Site__Agent__Observability, branch dev
- Key file: `site/keys/cl-8.omkneehealth.observability.json`, published in commit `41ed688b125c6cb39dfae0ec70486447f3885bd9` (signed by this key)
- Raw URL: https://raw.githubusercontent.com/SovereignWebsite/Site__Agent__Observability/41ed688b125c6cb39dfae0ec70486447f3885bd9/site/keys/cl-8.omkneehealth.observability.json

To check: decode the QR, then compare it with `json.dumps(json.load(open(keyfile))["bundle"], separators=(",", ":"))` of the raw file; the two must be equal, and the fingerprint must read `sha256:a67565e4a69baa84`.
