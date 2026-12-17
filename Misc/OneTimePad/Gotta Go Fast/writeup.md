# Gotta Go Fast

**Category:** Misc / One Time Pad · **Points:** 40

**Challenge files:** [`13372.py`](13372.py)

## Idea

The OTP key is `sha256(long_to_bytes(int(time.time())))`, constant within a second. Request the encrypted flag and immediately encrypt an all-zero buffer to leak the keystream, then XOR.

## Solution

```python
from pwn import remote
import json

r = remote("socket.cryptohack.org", 13372)
r.recvline()
send = lambda d: (r.sendline(json.dumps(d).encode()), json.loads(r.recvline()))[1]

# key = sha256(long_to_bytes(int(time.time()))), constant within one second.
# Encrypt all-zero bytes to leak the keystream, then XOR with the flag (same second).
ct = bytes.fromhex(send({"option": "get_flag"})["encrypted_flag"])
ks = bytes.fromhex(send({"option": "encrypt_data", "input_data": "00" * len(ct)})["encrypted_data"])
print(bytes(a ^ b for a, b in zip(ct, ks)))
#crypto{t00_f4st_t00_furi0u5}
```

## Flag

```text
crypto{t00_f4st_t00_furi0u5}
```
