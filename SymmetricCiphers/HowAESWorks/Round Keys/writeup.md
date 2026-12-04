# Round Keys

**Category:** Symmetric Ciphers / How AES Works · **Points:** 20

**Challenge files:** [`add_round_key.py`](add_round_key.py)

## Idea

AddRoundKey XORs every state byte with the corresponding round key byte.

## Solution

```python
state = [
    [206, 243, 61, 34],
    [171, 11, 93, 31],
    [16, 200, 91, 108],
    [150, 3, 194, 51],
]
round_key = [
    [173, 129, 68, 82],
    [223, 100, 38, 109],
    [32, 189, 53, 8],
    [253, 48, 187, 78],
]

def add_round_key(s, k):
    return [[a ^ b for a, b in zip(rs, rk)] for rs, rk in zip(s, k)]

print(bytes(sum(add_round_key(state, round_key), [])))
#crypto{r0undk3y}
```

## Flag

```text
crypto{r0undk3y}
```
