# Gaussian Reduction

**Category:** Post-Quantum / Lattices · **Points:** 50

## Idea

Gauss's 2D lattice reduction: repeatedly swap so the shorter vector is first, then subtract `round((u·v)/(v·v))·v` from u until the coefficient is 0. The flag is the inner product of the two reduced basis vectors.

## Solution

```python
# Gauss lattice reduction in 2D
v = [846835985, 9834798552]
u = [87502093, 123094980]
dot = lambda a, b: a[0]*b[0] + a[1]*b[1]
while True:
    if dot(u, u) < dot(v, v):
        v, u = u, v
    m = round(dot(u, v) / dot(v, v))
    if m == 0:
        break
    u = [u[0] - m*v[0], u[1] - m*v[1]]
print(dot(v, u))   # inner product of the reduced basis
#7410790865146821
```

## Flag

```text
7410790865146821
```
