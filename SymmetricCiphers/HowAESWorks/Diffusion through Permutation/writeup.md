# Diffusion through Permutation

**Category:** Symmetric Ciphers / How AES Works · **Points:** 30

**Challenge files:** [`diffusion.py`](diffusion.py)

## Idea

ShiftRows rotates row `i` left by `i`, so `inv_shift_rows` rotates right. Apply `inv_mix_columns` then `inv_shift_rows` and flatten the state.

## Solution

```python
src = open("diffusion.py").read().replace("???", "pass")
exec(src.split("state =")[0])  # loads mix_columns / inv_mix_columns

def inv_shift_rows(s):
    s[0][1], s[1][1], s[2][1], s[3][1] = s[3][1], s[0][1], s[1][1], s[2][1]
    s[0][2], s[1][2], s[2][2], s[3][2] = s[2][2], s[3][2], s[0][2], s[1][2]
    s[0][3], s[1][3], s[2][3], s[3][3] = s[1][3], s[2][3], s[3][3], s[0][3]

state = [
    [108, 106, 71, 86],
    [96, 62, 38, 72],
    [42, 184, 92, 209],
    [94, 79, 8, 54],
]
inv_mix_columns(state)
inv_shift_rows(state)
print(bytes(sum(state, [])))
#crypto{d1ffUs3R}
```

## Flag

```text
crypto{d1ffUs3R}
```
