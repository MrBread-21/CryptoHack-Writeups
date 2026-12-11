# Curves and Logs

**Category:** Elliptic Curves / Starter · **Points:** 40

## Idea

ECDH: the shared secret is `S = n_B * Q_A`. The flag is `crypto{SHA1(str(S.x)).hexdigest()}`.

## Solution

```python
from hashlib import sha1

p, a, b = 9739, 497, 1768
O = None

def add(P, Q):
    if P is O: return Q
    if Q is O: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return O
    if P == Q:
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    return x3, (lam * (x1 - x3) - y1) % p

def mul(n, P):
    R = O
    while n:
        if n & 1:
            R = add(R, P)
        P = add(P, P)
        n >>= 1
    return R

S = mul(1829, (815, 3190))  # shared secret = n_B * Q_A
print(f"crypto{{{sha1(str(S[0]).encode()).hexdigest()}}}")
#crypto{80e5212754a824d3a4aed185ace4f9cac0f908bf}
```

## Flag

```text
crypto{80e5212754a824d3a4aed185ace4f9cac0f908bf}
```
