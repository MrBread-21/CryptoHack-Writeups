# Point Addition

**Category:** Elliptic Curves / Starter · **Points:** 30

## Idea

Implement the addition law: slope `λ = (y2 - y1)/(x2 - x1)` (or `(3x1^2 + a)/(2y1)` when doubling), `x3 = λ^2 - x1 - x2`, `y3 = λ(x1 - x3) - y1`, all mod `p` (division = modular inverse). Then compute `P + P + Q + R`.

## Solution

```python
p, a, b = 9739, 497, 1768
O = None  # point at infinity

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

assert add((5274, 2841), (8669, 740)) == (1024, 4440)
P, Q, R = (493, 5564), (1539, 4742), (4403, 5202)
S = add(add(add(P, P), Q), R)
assert (S[1] ** 2 - S[0] ** 3 - a * S[0] - b) % p == 0
print(f"crypto{{{S[0]},{S[1]}}}")
#crypto{4215,2162}
```

## Flag

```text
crypto{4215,2162}
```
