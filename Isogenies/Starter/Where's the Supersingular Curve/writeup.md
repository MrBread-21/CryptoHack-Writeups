# Where's the Supersingular Curve

**Category:** Isogenies / Starter · **Points:** 25

**Challenge files:** [`curves.sage`](curves.sage)

## Idea

Iterate over all the listed Montgomery curves over `F_(2^127-1)` and test `E.is_supersingular()`. The supersingular one has `A = 170141183460469230846243588177825628225` (= (p+1)^2/4, a telltale value).

## Solution

```python
from sage.all import *
p = 2**127 - 1
F = GF(p)
exec("A_coefficients = " + open("curves.sage").read().split("A_coefficients = ")[1].split("]")[0] + "]")
for A in A_coefficients:
    E = EllipticCurve(F, [0, A, 0, 1, 0])
    if E.is_supersingular():
        print(A); break
#170141183460469230846243588177825628225
```

## Flag

```text
170141183460469230846243588177825628225
```
