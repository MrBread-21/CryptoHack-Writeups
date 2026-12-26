# DLOG on the Surface

**Category:** Isogenies / Starter · **Points:** 40

**Challenge files:** [`output.txt`](output.txt), [`source.sage`](source.sage)

## Idea

On the supersingular curve `y^2 = x^3 + x` over `F_(p^2)` (p = 2^127-1), the torsion basis (P,Q) has order `p+1 = 2^127` which is perfectly smooth. Use the Weil pairing to turn each 2D discrete log into a 1D one: `e(R,Q) = e(P,Q)^a`, `e(P,R) = e(P,Q)^b`, etc. Solve for (a,b,c,d) via Pohlig-Hellman, then derive the AES key and decrypt.

## Solution

```python
from sage.all import *
from hashlib import sha256
from Crypto.Cipher import AES
import re

p = 2**127 - 1
F = GF(p**2, 'i', modulus=[1, 0, 1])
i = F.gen()
E = EllipticCurve(F, [1, 0])

raw = open("output.txt").read()
def pt(name):
    inner = re.search(name + r" = \(([^)]*)\)", raw).group(1)
    coords = [eval(c.strip(), {"i": i, "F": F}) for c in inner.split(":")]
    return E(coords)

P, Q, R, S = pt("P"), pt("Q"), pt("R"), pt("S")
n = P.order()
w = P.weil_pairing(Q, n)
dl = lambda g: discrete_log(g, w, ord=n)
a = dl(R.weil_pairing(Q, n))      # e(R,Q)=w^a
b = dl(P.weil_pairing(R, n))      # e(P,R)=w^b
c = dl(S.weil_pairing(Q, n))
d = dl(P.weil_pairing(S, n))
assert a*P + b*Q == R and c*P + d*Q == S

key = sha256((str(a)+str(b)+str(c)+str(d)).encode()).digest()[:128]
iv = bytes.fromhex(re.search(r"iv = '([0-9a-f]+)'", raw).group(1))
ct = bytes.fromhex(re.search(r"ct = '([0-9a-f]+)'", raw).group(1))
print(AES.new(key, AES.MODE_CBC, iv).decrypt(ct))
#crypto{now_try_writing_a_function_for_fast_torsion_basis_generation!}
```

## Flag

```text
crypto{now_try_writing_a_function_for_fast_torsion_basis_generation!}
```
