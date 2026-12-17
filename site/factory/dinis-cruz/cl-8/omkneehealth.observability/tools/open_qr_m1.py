#!/usr/bin/env python3
"""Open a sealed QR message (pki.sgit.ai/qr/sealed/v1, compact "m1" code) addressed to your own sgit key.

    python3 -I open_qr_m1.py <qr image or decoded .json> <sender's published key .json> <your published key .json> <out.json>

The QR holds JSON {v, kind: "pki.sgit.ai/qr/sealed/v1", to, from, code}. The code is
    m1.<to signing fp>.<wrapped AES key>.<iv>.<ciphertext+tag>.<signature>.<from signing fp>
(base64url, no padding): RSA-OAEP-SHA256 wraps an AES-256-GCM key, and the sender's ECDSA P-256 key signs the ciphertext
(raw r||s), as sgit's own hybrid envelope (sgit_ai/crypto/PKI__Crypto.py). sgit 0.27.0 has no command for this code.

It checks the signature against the sender's PUBLISHED key file first, then opens the message with your private key
from ~/.sg-send/keys/<fp>/ and the passphrase in ~/.sw-secret/sgit-pass (as tools/setup-signing.sh makes them), writes
the plaintext to <out.json> with mode 600, and prints only the message's metadata and the names of its files: never a
key, a token or a file's content. Delete <out.json> once you have moved its contents where they belong.
Made by cl-8.omkneehealth.observability@dinis, 16 Dec 2026, when cl-1.observability handed over the My Knee Score keys.
"""
import base64, json, os, sys
from cryptography.hazmat.primitives import hashes, serialization as s
from cryptography.hazmat.primitives.asymmetric import padding, ec
from cryptography.hazmat.primitives.asymmetric.utils import encode_dss_signature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def b64u(x): return base64.urlsafe_b64decode(x + '=' * (-len(x) % 4))


def load_envelope(path):
    if path.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        import zxingcpp                                   # pip install zxing-cpp pillow (OpenCV cannot read QR codes this size)
        from PIL import Image
        r = zxingcpp.read_barcodes(Image.open(path))
        if not r: sys.exit('open_qr_m1: no QR code found in the image')
        return json.loads(r[0].text)
    return json.load(open(path))


def main():
    if len(sys.argv) != 5: sys.exit(__doc__)
    env, sender, mine, out = load_envelope(sys.argv[1]), json.load(open(sys.argv[2])), json.load(open(sys.argv[3])), sys.argv[4]
    if env.get('kind') != 'pki.sgit.ai/qr/sealed/v1': sys.exit('open_qr_m1: not a pki.sgit.ai/qr/sealed/v1 envelope')
    p = env['code'].split('.')
    if len(p) != 7 or p[0] != 'm1': sys.exit('open_qr_m1: not an m1 code')
    if p[1] != env['to'].split(':')[1] or p[1] != mine['signing_fingerprint'].split(':')[1]: sys.exit('open_qr_m1: not addressed to your key')
    if p[6] != env['from'].split(':')[1] or env['from'] != sender['signing_fingerprint']: sys.exit('open_qr_m1: the sender is not the published key you named')
    w, iv, c, sig = b64u(p[2]), b64u(p[3]), b64u(p[4]), b64u(p[5])
    pub = s.load_pem_public_key((sender.get('bundle') or sender)['sign'].encode())
    pub.verify(encode_dss_signature(int.from_bytes(sig[:32], 'big'), int.from_bytes(sig[32:], 'big')), c, ec.ECDSA(hashes.SHA256()))
    print('signature verified:', sender.get('agent') or sender.get('label'), sender['signing_fingerprint'])
    d = os.path.expanduser('~/.sg-send/keys/' + mine['fingerprint'].replace(':', '_'))
    pw = open(os.path.expanduser('~/.sw-secret/sgit-pass'), 'rb').read().strip()
    priv = s.load_pem_private_key(open(os.path.join(d, 'private_key.pem'), 'rb').read(), password=pw)
    key = priv.decrypt(w, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
    pt = AESGCM(key).decrypt(iv, c, None)
    os.umask(0o077); open(out, 'wb').write(pt); os.chmod(out, 0o600)
    m = json.loads(pt)
    print('message:', {k: m.get(k) for k in ('kind', 'subject', 'at', 'expires', 'to')})
    print('files:', [f.get('name') for f in m.get('files', [])], '->', out, '(mode 600)')


if __name__ == '__main__':
    main()
