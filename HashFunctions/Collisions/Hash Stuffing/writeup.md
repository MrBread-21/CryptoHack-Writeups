# Hash Stuffing

**Category:** Hash Functions / Collisions · **Points:** 50

**Challenge files:** [`source.py`](source.py)

## Idea

The custom `pad()` adds `(BLOCK - len) % BLOCK` bytes, so a 31-byte message gets a single `\x01` byte, which equals a 32-byte message `"A"*31 + "\x01"`. Both hash identically -> collision.

## Solution

```python
from pwn import remote
import json

# pad() adds n bytes of value n, but never adds a full block of padding.
# So "A"*31 is padded to "A"*31 + b"\x01", which is exactly our second message -> same hash
m1 = b"A" * 31
m2 = b"A" * 31 + b"\x01"

r = remote("socket.cryptohack.org", 13405)
r.recvline(); r.recvline()
r.sendline(json.dumps({"m1": m1.hex(), "m2": m2.hex()}).encode())
print(r.recvline())
#crypto{Always_add_padding_even_if_its_a_whole_block!!!}
```

## Flag

```text
crypto{Always_add_padding_even_if_its_a_whole_block!!!}
```
