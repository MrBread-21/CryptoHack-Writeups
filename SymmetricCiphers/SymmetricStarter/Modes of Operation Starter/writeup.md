# Modes of Operation Starter

**Category:** Symmetric Ciphers / Symmetric Starter · **Points:** 15

**Challenge files:** [`source.py`](source.py)

## Idea

The API gives us the encrypted flag and also a decryption endpoint with the same key - just decrypt it.

## Solution

```python
import requests

URL = "https://aes.cryptohack.org/block_cipher_starter"
ct = requests.get(f"{URL}/encrypt_flag/").json()["ciphertext"]
pt = requests.get(f"{URL}/decrypt/{ct}/").json()["plaintext"]  # the server decrypts for us
print(bytes.fromhex(pt))
#crypto{bl0ck_c1ph3r5_4r3_f457_!}
```

## Flag

```text
crypto{bl0ck_c1ph3r5_4r3_f457_!}
```
