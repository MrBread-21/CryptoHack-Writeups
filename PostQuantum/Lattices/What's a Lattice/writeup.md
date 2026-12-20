# What's a Lattice?

**Category:** Post-Quantum / Lattices · **Points:** 40

## Idea

Volume of the fundamental domain = `|det|` of the basis matrix. For the three given 3D vectors `|det| = 255`.

## Solution

```python
import numpy as np
A = np.array([[6,2,-3],[5,1,4],[2,7,1]])
print(int(round(abs(np.linalg.det(A)))))
#255
```

## Flag

```text
255
```
