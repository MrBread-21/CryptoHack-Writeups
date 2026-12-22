# LWE Low Bits Message

**Category:** Post-Quantum / Learning With Errors 1 · **Points:** 20

**Challenge files:** [`lwe-low-bits.sage`](lwe-low-bits.sage), [`output.txt`](output.txt)

## Idea

Here `b - A·S = m + p·e (mod q)` with the message in the low bits. Lift `(b-A·S) mod q` to the balanced range `(-q/2, q/2]` (the error can be negative), then reduce mod p to drop `p·e`, giving `m = 147`.

## Solution

```python
import re
raw = open("output.txt").read()
# find p, q from the sage file
src = open("lwe-low-bits.sage").read()
p = int(re.search(r"p\s*=\s*(\w+)", src).group(1), 0)
q = int(re.search(r"q\s*=\s*(\w+)", src).group(1), 0)
nums = lambda tag: [int(x) for x in re.search(tag + r"\s*=\s*\(([^)]*)\)", raw).group(1).split(",")]
S, A = nums("S"), nums("A")
b = int(re.search(r"b\s*=\s*(\d+)", raw).group(1))
# b = A.S + m + p*e (mod q); message is in the LOW bits -> reduce mod p
t = (b - sum(a*s for a, s in zip(A, S))) % q
tb = t if t <= q//2 else t - q   # balanced lift (error may be negative)
print(tb % p)
#147
```

## Flag

```text
147
```
