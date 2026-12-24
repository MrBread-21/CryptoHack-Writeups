# No Random, No Bias

**Category:** Elliptic Curves / Signatures · **Points:** 120

**Challenge files:** [`output.txt`](output.txt), [`source.py`](source.py)

## Idea

The ECDSA nonce is `sha1(...)`, only 160 bits, while q is 256 bits — a biased nonce. Each signature gives `k_i = u_i + t_i·d (mod q)` with `k_i < 2^160`. Build a hidden-number-problem lattice from the 3 signatures and LLL-reduce it to recover the private key `d`. The flag point is `T = d·Q` with `Q.x = bytes_to_long(FLAG)`, so `Q = d^-1·T` and the x-coordinate decodes to the flag.

## Solution

```python
from sage.all import *
from hashlib import sha1
from Crypto.Util.number import bytes_to_long, long_to_bytes
import re, ast

p = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
b = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
q = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
E = EllipticCurve(GF(p), [-3, b])

raw = open("output.txt").read()
fx, fy = [int(v) for v in re.search(r"Hidden flag:\s*\((\d+),\s*(\d+)\)", raw).groups()]
sigs = [ast.literal_eval(l) for l in raw.splitlines() if l.strip().startswith("{'msg'")]

B = 2**160                      # nonce = sha1 digest, so k < 2^160
rs, ss, hs = [], [], []
for sg in sigs:
    rs.append(int(sg["r"], 16)); ss.append(int(sg["s"], 16))
    hs.append(bytes_to_long(sha1(sg["msg"].encode()).digest()))

# HNP lattice: k_i = u_i + t_i*d (mod q), with small k_i
t = [rs[i] * inverse_mod(ss[i], q) % q for i in range(3)]
u = [hs[i] * inverse_mod(ss[i], q) % q for i in range(3)]
M = Matrix(ZZ, [
    [q*q, 0, 0, 0, 0],
    [0, q*q, 0, 0, 0],
    [0, 0, q*q, 0, 0],
    [q*t[0], q*t[1], q*t[2], B, 0],
    [q*u[0], q*u[1], q*u[2], 0, q*B]])
T = E(fx, fy)
for row in M.LLL():
    if row[3] == 0:
        continue
    d = int(row[3] // B) % q            # 4th coord = d*B
    for cand in (d, q - d):
        if cand % q == 0:
            continue
        Q = inverse_mod(int(cand), q) * T
        flag = long_to_bytes(int(Q.xy()[0]))
        if b"crypto" in flag:
            print(flag); exit()
#crypto{3mbrac3_r4nd0mn3ss}
```

## Flag

```text
crypto{3mbrac3_r4nd0mn3ss}
```
