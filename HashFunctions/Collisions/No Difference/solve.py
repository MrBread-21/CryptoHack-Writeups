from pwn import remote
import json

# Load the server's hash (strip the listener import and the Challenge class)
src = open("13395.py").read()
src = src[:src.index("class Challenge")].replace("from utils import listener", "")
exec(src)  # defines SBOX, permute, substitute, hash

# The S-box has only 104 distinct outputs out of 256 inputs, so the hash is far from
# injective. A quick search over 4-byte blocks of the form b"\xXX\xYY\x00\x00" finds a
# collision almost immediately.
seen = {}
for v in range(1 << 16):
    m = bytes([v & 0xff, (v >> 8) & 0xff, 0, 0])
    h = hash(m)
    if h in seen:
        a, b = seen[h], m
        break
    seen[h] = m

r = remote("socket.cryptohack.org", 13395)
r.recvline()
r.sendline(json.dumps({"a": a.hex(), "b": b.hex()}).encode())
print(r.recvline())
#crypto{n0_d1ff_n0_pr0bl3m}
