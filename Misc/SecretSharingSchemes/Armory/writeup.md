# Armory

**Category:** Misc / Secret Sharing Schemes · **Points:** 100

**Challenge files:** [`armory.py`](armory.py), [`share.txt`](share.txt)

## Idea

Shamir sharing (threshold 3) but the polynomial coefficients are a deterministic sha256 chain: `c1 = sha256(secret)`, `c2 = sha256(c1)`. The one published share's x-coordinate IS `c1`, so `c2 = sha256(c1)` is recomputable and `secret = y - c1*x - c2*x^2 (mod p)`.

## Solution

```python
import hashlib
from Crypto.Util.number import long_to_bytes

PRIME = 77793805322526801978326005188088213205424384389488111175220421173086192558047
x1, y1 = eval(open("share.txt").read().strip())

# Coefficients are a deterministic sha256 chain: c1 = sha256(secret), c2 = sha256(c1).
# The share x-coordinate IS c1, so we can recompute c2 = sha256(c1_bytes).
c1 = x1
c2 = int.from_bytes(hashlib.sha256(long_to_bytes(c1, 32)).digest(), "big")

# poly(x1) = secret + c1*x1 + c2*x1^2 = y1 (and c1 = x1)
secret = (y1 - c1 * x1 - c2 * x1 * x1) % PRIME
print(long_to_bytes(secret))
#crypto{fr46m3n73d_b4ckup_vuln?}
```

## Flag

```text
crypto{fr46m3n73d_b4ckup_vuln?}
```
