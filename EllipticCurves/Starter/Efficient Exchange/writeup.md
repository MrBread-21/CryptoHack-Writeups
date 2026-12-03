# Efficient Exchange

**Category:** Elliptic Curves / Starter · **Points:** 50

**Challenge files:** [`__pycache__`](__pycache__), [`decrypt.py`](decrypt.py)

## Idea

Only `x(Q_A)` is sent. Recover `y` from `y^2 = x^3 + ax + b`; since `p ≡ 3 (mod 4)`, `y = (y^2)^((p+1)/4)`. Either root gives the same x-coordinate of `n_B * Q_A`. Decrypt with the provided `decrypt.py`.

## Solution

```python
from decrypt import decrypt_flag  # helper given by the challenge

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

x = 4726
y = pow(x ** 3 + a * x + b, (p + 1) // 4, p)  # p = 3 mod 4 -> easy square root
S = mul(6534, (x, y))
print(decrypt_flag(S[0], "cd9da9f1c60925922377ea952afc212c",
                   "febcbe3a3414a730b125931dccf912d2239f3e969c4334d95ed0ec86f6449ad8"))
#crypto{3ff1c1ent_k3y_3xch4ng3}
```

## Flag

```text
crypto{3ff1c1ent_k3y_3xch4ng3}
```
