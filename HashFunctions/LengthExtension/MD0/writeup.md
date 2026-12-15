# MD0

**Category:** Hash Functions / Length Extension · **Points:** 80

**Challenge files:** [`13388.py`](13388.py)

## Idea

The "MD0" MAC = AES-based Merkle-Damgard over `key || data` with no length in the compression. Sign a one-block message M; the returned tag is exactly the chaining state after `key|M|padblock`. Continue the fold with our `admin=True` block plus the final padding block to forge the tag for an extended message.

## Solution

```python
from pwn import remote
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import json

bxor = lambda a, b: bytes(x ^ y for x, y in zip(a, b))
compress = lambda blk, out: bxor(AES.new(blk, AES.MODE_ECB).encrypt(out), out)

r = remote("socket.cryptohack.org", 13388)
r.recvline()
send = lambda d: (r.sendline(json.dumps(d).encode()), json.loads(r.recvline()))[1]

# hash(x) = fold over pad(x) in 16-byte blocks. key is 16 bytes.
# sign(M) with M = 16 bytes -> server hashes pad(key + M) = key | M | (0x10*16 padding block).
# So the returned signature IS the chaining state after those 3 blocks.
M = b"A" * 16
sig = bytes.fromhex(send({"option": "sign", "message": M.hex()})["signature"])

glue = bytes([16]) * 16                 # the padding block that sign() already absorbed
admin = b"admin=True".ljust(16, b"\x00")  # our appended block (contains admin=True)
data = M + glue + admin                 # server will hash pad(key + data)

# Continue folding from sig: admin block, then the final full padding block pad() adds
state = compress(admin, sig)
state = compress(bytes([16]) * 16, state)

print(send({"option": "get_flag", "message": data.hex(), "signature": state.hex()}))
#crypto{l3ngth_3xT3nd3r}
```

## Flag

```text
crypto{l3ngth_3xT3nd3r}
```
