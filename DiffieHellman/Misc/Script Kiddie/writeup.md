# Script Kiddie

**Category:** Diffie-Hellman / Misc · **Points:** 70

**Challenge files:** [`output.txt`](output.txt), [`script.py`](script.py)

## Idea

The script uses `g ^ a % p` - in Python `^` is XOR and `%` binds tighter, so `B = g XOR b`. Hence `b = B XOR g` and the shared secret is `A XOR b`.

## Solution

```python
import sys
sys.path.append("../../Starter/Deriving Symmetric Keys")
from decrypt import decrypt_flag

exec(open("output.txt").read().replace(":", " ="))  # p, g, A, B, iv, encrypted_flag

# The script uses ^ (XOR!) instead of pow, and % binds tighter: B = g ^ (b % p)
b = B ^ g
shared = A ^ b
print(decrypt_flag(shared, iv, encrypted_flag))
#crypto{b3_c4r3ful_w1th_y0ur_n0tati0n}
```

## Flag

```text
crypto{b3_c4r3ful_w1th_y0ur_n0tati0n}
```
