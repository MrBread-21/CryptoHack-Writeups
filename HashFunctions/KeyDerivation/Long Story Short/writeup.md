# Long Story Short

**Category:** Hash Functions / Key Derivation · **Points:** 60

**Challenge files:** [`13434.py`](13434.py)

## Idea

The 128-byte operator passphrase exceeds the HMAC block size (64 bytes), so PBKDF2-HMAC-SHA256 first replaces it with `sha256(passphrase)` = the published fingerprint. Sending the 32-byte fingerprint as `passphrase_hex` yields the same effective HMAC key -> same derived AES key -> the vault opens.

## Solution

```python
from pwn import remote
import json

# The 128-byte operator passphrase is longer than the HMAC block size (64 bytes),
# so PBKDF2-HMAC-SHA256 pre-hashes it to sha256(passphrase) = the published FINGERPRINT.
# Sending the 32-byte fingerprint as passphrase_hex gives HMAC the same effective key
# (both zero-padded to 64 bytes) -> same derived key -> the vault opens.
r = remote("socket.cryptohack.org", 13434)
info = json.loads(r.recvline())
fp = info["passphrase_fingerprint"]
r.sendline(json.dumps({"passphrase_hex": fp}).encode())
print(json.loads(r.recvline())["msg"])
#crypto{hm4c_47e_my_l0n6_k3y}
```

## Flag

```text
crypto{hm4c_47e_my_l0n6_k3y}
```
