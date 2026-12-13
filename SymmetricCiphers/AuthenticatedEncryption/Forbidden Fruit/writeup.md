# Forbidden Fruit

**Category:** Symmetric Ciphers / Authenticated Encryption · **Points:** 150

**Challenge files:** [`source.py`](source.py)

## Idea

AES-GCM with a reused nonce ("forbidden attack"). For one-block messages with the same AAD, `T = C*H^2 ^ (terms independent of C)`, so `T1 ^ T2 = (C1 ^ C2) * H^2` in GF(2^128).
This gives `H^2`, and `H = (H^2)^(2^127)`. Then `E_K(J0) = T1 ^ GHASH(A, C1)`. The encrypt endpoint still returns the ciphertext of `give me the flag`, so we compute its valid tag and decrypt.

## Solution

```python
import requests

URL = "https://aes.cryptohack.org/forbidden_fruit"
enc = lambda pt: requests.get(f"{URL}/encrypt/{pt.hex()}/").json()

# GF(2^128) multiplication in GCM's bit order
def mul(x, y):
    R, z = 0xE1 << 120, 0
    for i in range(127, -1, -1):
        if y >> i & 1:
            z ^= x
        x = (x >> 1) ^ R if x & 1 else x >> 1
    return z

def ghash(H, aad, ct):
    blocks = [aad.ljust(16, b"\0"), ct, (len(aad) * 8).to_bytes(8, "big") + (len(ct) * 8).to_bytes(8, "big")]
    x = 0
    for b in blocks:
        x = mul(x ^ int.from_bytes(b, "big"), H)
    return x

# Nonce reuse: for one-block messages  tag = C*H^2 ^ (stuff that doesn't depend on C)
# -> T1 ^ T2 = (C1 ^ C2) * H^2   ->  H^2, and sqrt(x) = x^(2^127) in GF(2^128)
def power(x, e):
    r = 1 << 127  # "1" in GCM bit order
    while e:
        if e & 1:
            r = mul(r, x)
        x, e = mul(x, x), e >> 1
    return r

r1, r2 = enc(b"A" * 16), enc(b"B" * 16)
c1, c2 = int(r1["ciphertext"], 16), int(r2["ciphertext"], 16)
t1, t2 = int(r1["tag"], 16), int(r2["tag"], 16)
H2 = mul(t1 ^ t2, power(c1 ^ c2, 2 ** 128 - 2))   # (T1^T2) / (C1^C2)
H = power(H2, 2 ** 127)
aad = b"CryptoHack"
mask = t1 ^ ghash(H, aad, bytes.fromhex(r1["ciphertext"]))  # = E_K(J0)

# Encrypt the forbidden message (we still get the ciphertext) and forge its tag
ct = bytes.fromhex(enc(b"give me the flag")["ciphertext"])
tag = (ghash(H, aad, ct) ^ mask).to_bytes(16, "big")
res = requests.get(f"{URL}/decrypt/{r1['nonce']}/{ct.hex()}/{tag.hex()}/{aad.hex()}/").json()
print(bytes.fromhex(res["plaintext"]))
#crypto{https://github.com/attr-encrypted/encryptor/pull/22}
```

## Flag

```text
crypto{https://github.com/attr-encrypted/encryptor/pull/22}
```
