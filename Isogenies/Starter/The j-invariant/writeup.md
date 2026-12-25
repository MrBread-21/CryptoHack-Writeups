# The j-invariant

**Category:** Isogenies / Starter · **Points:** 20

## Idea

Compute the j-invariant of the supersingular curve `y^2 = x^3 + 145x + 49 mod 163` directly with Sage: `E.j_invariant() = 127`.

## Solution

```python
from sage.all import *
# j-invariant of the supersingular curve
E = EllipticCurve(GF(163), [145, 49])
print(E.j_invariant())
#127
```

## Flag

```text
127
```
