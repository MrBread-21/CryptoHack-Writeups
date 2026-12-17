# Merkle Trees

**Category:** Hash Functions / Hash-based Cryptography · **Points:** 25

**Challenge files:** [`generate.py`](generate.py), [`output.txt`](output.txt)

## Idea

Each line is a Merkle tree where a true bit means the leaves a,b,c,d honestly rebuild the root (a false bit perturbs b with random bias). Recompute `merge(merge(a,b), merge(c,d))` and compare to the root: equal -> bit 1, else bit 0. Concatenate the bits into the flag.

## Solution

```python
from hashlib import sha256

h = lambda x: sha256(x).digest()
merge = lambda a, b: h(a + b)

# Each line is a valid Merkle tree iff the leaves a,b,c,d rebuild the given root
# (is_true adds no bias to b). Recover one flag bit per line (1 = valid proof).
bits = ""
for line in open("output.txt"):
    a, b, c, d, root = [bytes.fromhex(x) for x in eval(line)]
    left, right = merge(a, b), merge(c, d)
    bits += "1" if merge(left, right) == root else "0"

n = int(bits, 2)  # leading zero bits were dropped by bin(); from_bytes restores them
print(n.to_bytes((n.bit_length() + 7) // 8, "big"))
#crypto{U_are_R3ady_For_S4plins_ch4lls}
```

## Flag

```text
crypto{U_are_R3ady_For_S4plins_ch4lls}
```
