# Scalar Multiplication

**Category:** Elliptic Curves / Starter · **Points:** 35

## Idea

Scalar multiplication with double-and-add: walk through the bits of `n`, adding the current power-of-two multiple of `P` when the bit is 1.

## Solution

```python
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

def mul(n, P):  # double-and-add
    R = O
    while n:
        if n & 1:
            R = add(R, P)
        P = add(P, P)
        n >>= 1
    return R

assert mul(1337, (5323, 5438)) == (1089, 6931)
Q = mul(7863, (2339, 2213))
print(f"crypto{{{Q[0]},{Q[1]}}}")
#crypto{9467,2742}
```

## Flag

```text
crypto{9467,2742}
```
