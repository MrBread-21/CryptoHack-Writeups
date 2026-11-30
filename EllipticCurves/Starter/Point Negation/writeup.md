# Point Negation

**Category:** Elliptic Curves / Starter · **Points:** 10

## Idea

The inverse of `P = (x, y)` is the reflection `-P = (x, -y mod p)`, since the line through `P` and `-P` is vertical and meets `O`.

## Solution

```python
p = 9739
x, y = 8045, 6936
# -P = (x, -y mod p)
print(f"crypto{{{x},{-y % p}}}")
#crypto{8045,2803}
```

## Flag

```text
crypto{8045,2803}
```
