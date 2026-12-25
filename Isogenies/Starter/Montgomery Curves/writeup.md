# Montgomery Curves

**Category:** Isogenies / Starter · **Points:** 30

## Idea

Transform the short-Weierstrass curve to Montgomery form `y^2 = x^3 + A x^2 + x` with Sage's `montgomery_model()`; the coefficient `A = 723347356`.

## Solution

```python
from sage.all import *
E = EllipticCurve(GF(1912812599), [312589632, 654443578])
# A = x^2 coefficient of the Montgomery model y^2 = x^3 + A x^2 + x
print(E.montgomery_model().a2())
#723347356
```

## Flag

```text
723347356
```
