# No Leaks

**Category:** Misc / One Time Pad · **Points:** 100

**Challenge files:** [`13370.py`](13370.py)

## Idea

The OTP byte is never 0 (the server asserts c != p), so at each position the ciphertext byte takes every value EXCEPT the flag byte. Collect many samples; the single value missing at each position is the flag byte.

## Solution

```python
from pwn import remote
import json, base64

# The OTP byte is never 0 (the server asserts c != p), so at each position the ciphertext
# byte takes every value EXCEPT the flag byte. Collect samples until one value is missing.
seen = [set() for _ in range(20)]

def connect():
    r = remote("socket.cryptohack.org", 13370)
    r.recvline()
    return r

r = connect()
while not all(len(s) == 255 for s in seen):
    try:
        r.sendline(json.dumps({"msg": "request"}).encode())
        resp = json.loads(r.recvline())
    except EOFError:
        r = connect(); continue
    if "ciphertext" not in resp:           # occasional "Leaky ciphertext" rejection
        continue
    for i, b in enumerate(base64.b64decode(resp["ciphertext"])):
        seen[i].add(b)

print(bytes(({*range(256)} - s).pop() for s in seen))
#crypto{unr4nd0m_07p}
```

## Flag

```text
crypto{unr4nd0m_07p}
```
