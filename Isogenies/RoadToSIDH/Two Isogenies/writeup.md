# Two Isogenies

**Category:** Isogenies / Road to SIDH · **Points:** 30

## Idea

Build the supersingular curve `E: y^2 = x^3 + x` over `F_(p^2)` and compute the 2-isogeny with kernel `<(i,0)>` via `E.isogeny(K)`. The flag is the j-invariant of the codomain.

## Solution

```python
from sage.all import *
p = 2**18 * 3**13 - 1
F = GF(p**2, 'i', modulus=[1, 0, 1]); i = F.gen()
E = EllipticCurve(F, [1, 0])
# 2-isogeny with kernel <(i,0)>; flag is j(E') of the codomain
print(E.isogeny(E(i, 0)).codomain().j_invariant())
#287496
```

## Flag

```text
287496
```
