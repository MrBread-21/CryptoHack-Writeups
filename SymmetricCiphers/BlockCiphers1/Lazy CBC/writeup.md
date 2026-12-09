# Lazy CBC

**Category:** Symmetric Ciphers / Block Ciphers 1 · **Points:** 60

**Challenge files:** [`source.py`](source.py)

## Idea

The IV is the key. Submit `C || 0 || C`: decryption gives `P1 = D(C) XOR KEY` and `P3 = D(C) XOR 0`, and the error message leaks the plaintext. So `KEY = P1 XOR P3`.

## Solution

```python
import requests

URL = "https://aes.cryptohack.org/lazy_cbc"

# IV = KEY. Send C || 0 || C: then P1 = D(C) ^ KEY and P3 = D(C) ^ 0, so KEY = P1 ^ P3.
c = "41" * 16
err = requests.get(f"{URL}/receive/{c + '00' * 16 + c}/").json()["error"]
p = bytes.fromhex(err.split(": ")[1])
key = bytes(a ^ b for a, b in zip(p[:16], p[32:]))
print(bytes.fromhex(requests.get(f"{URL}/get_flag/{key.hex()}/").json()["plaintext"]))
#crypto{50m3_p30pl3_d0n7_7h1nk_IV_15_1mp0r74n7_?}
```

## Flag

```text
crypto{50m3_p30pl3_d0n7_7h1nk_IV_15_1mp0r74n7_?}
```
