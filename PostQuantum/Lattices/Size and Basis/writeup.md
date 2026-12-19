# Size and Basis

**Category:** Post-Quantum / Lattices · **Points:** 15

## Idea

The size (norm) of `v=(4,6,2,5)` is `sqrt(16+36+4+25)=sqrt(81)=9`.

## Solution

```python
import math
v = [4, 6, 2, 5]
print(int(math.isqrt(sum(x*x for x in v))) if math.isqrt(sum(x*x for x in v))**2==sum(x*x for x in v) else math.sqrt(sum(x*x for x in v)))
#9
```

## Flag

```text
9
```
