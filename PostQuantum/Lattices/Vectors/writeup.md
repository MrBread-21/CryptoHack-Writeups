# Vectors

**Category:** Post-Quantum / Lattices · **Points:** 10

## Idea

Inner-product arithmetic: `3·(2v - w)·2·u = 6·((2v-w)·u)`. With `2v-w=(3,12,6)` and `u=(7,7,2)`, the dot product is 117, times 6 = 702.

## Solution

```python
import numpy as np
v, w, u = np.array([2,6,3]), np.array([1,0,0]), np.array([7,7,2])
# 3 * (2v - w) . 2u  = 6 * ((2v-w) . u)
print(int(3 * np.dot(2*v - w, 2*u)))
#702
```

## Flag

```text
702
```
