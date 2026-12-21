# LWE High Bits Message

**Category:** Post-Quantum / Learning With Errors 1 · **Points:** 15

**Challenge files:** [`lwe-high-bits.sage`](lwe-high-bits.sage), [`output.txt`](output.txt)

## Idea

With the secret `S` known, `b - A·S = m·Δ + e (mod q)`. Since the message sits in the high bits (`Δ = round(q/p)`) and `|e| < Δ/2`, rounding `((b-A·S) mod q)/Δ` removes the error and gives `m = 201`.

## Solution

```python
import re

p, q = 257, 0x10001
delta = round(q / p)
raw = open("output.txt").read()
nums = lambda tag: [int(x) for x in re.search(tag + r"\s*=\s*\(([^)]*)\)", raw).group(1).split(",")]
S = nums("S")
A = nums("A")
b = int(re.search(r"b\s*=\s*(\d+)", raw).group(1))

# b = A.S + m*delta + e (mod q); recover m*delta + e then round away the error
t = (b - sum(a * s for a, s in zip(A, S))) % q
m = round(t / delta)
print(m)
#201
```

## Flag

```text
201
```
