# Gram Schmidt

**Category:** Post-Quantum / Lattices · **Points:** 30

## Idea

Gram-Schmidt WITHOUT normalisation: subtract the projection of each vector onto the previous orthogonal vectors (`v -= (v·u)/(u·u) * u`). The 2nd component of `u4` to 5 s.f. is 0.91611.

## Solution

```python
import numpy as np
B = np.array([[4,1,3,-1],[2,1,-3,4],[1,0,-2,7],[6,2,9,-5]], float)
U = []
for v in B:
    for u in U:
        v = v - np.dot(v, u)/np.dot(u, u) * u   # project out (orthogonal, not normalised)
    U.append(v)
print(f"{U[3][1]:.5g}")   # 2nd component of u4, 5 s.f.
#0.91611
```

## Flag

```text
0.91611
```
