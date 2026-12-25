# Image Point Arithmetic

**Category:** Isogenies / Starter · **Points:** 30

## Idea

An isogeny is a group homomorphism, so `phi(P+Q) = phi(P) + phi(Q)`. Recover the target curve E' from the two image points (solve for a,b), add them on E', and read the x-coordinate 37097.

## Solution

```python
from sage.all import *
# An isogeny is a group homomorphism: phi(P+Q) = phi(P) + phi(Q) on E'.
p = 63079
F = GF(p)
px, py, qx, qy = F(48622), F(27709), F(9460), F(13819)
a = (py**2 - qy**2 - px**3 + qx**3) / (px - qx)   # recover E' from the two image points
b = py**2 - px**3 - a*px
Ep = EllipticCurve(F, [a, b])
print((Ep(px, py) + Ep(qx, qy)).xy()[0])
#37097
```

## Flag

```text
37097
```
