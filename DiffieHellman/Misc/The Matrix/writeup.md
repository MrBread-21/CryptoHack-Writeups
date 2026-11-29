# The Matrix

**Category:** Diffie-Hellman / Misc · **Points:** 75

**Challenge files:** [`flag.enc`](flag.enc), [`the_matrix.sage`](the_matrix.sage)

## Idea

Ciphertext `C = M^E` with `M` a 50x50 invertible matrix over GF(2). The order of any element of GL(50, 2) divides `L = 2^6 * lcm(2^i - 1 : i <= 50)`.
`E = 31337` is coprime to `L`, so `M = C^(E^-1 mod L)`. Matrices are stored as rows of bits (Python ints) for fast multiplication. Read the flag bits column by column.

## Solution

```python
from math import lcm

N, E = 50, 31337
# GF(2) matrix: each row stored as an int (bit j = column j)
C = [int(row[::-1], 2) for row in open("flag.enc").read().split()]

def mul(A, B):
    res = []
    for row in A:
        r = 0
        for j in range(N):
            if row >> j & 1:
                r ^= B[j]
        res.append(r)
    return res

def mpow(A, e):
    R = [1 << i for i in range(N)]  # identity
    while e:
        if e & 1:
            R = mul(R, A)
        A = mul(A, A)
        e >>= 1
    return R

# The order of any invertible 50x50 matrix over GF(2) divides L = 2^6 * lcm(2^i - 1, i <= 50)
L = 64 * lcm(*[2 ** i - 1 for i in range(1, N + 1)])
M = mpow(C, pow(E, -1, L))  # (M^E)^(E^-1) = M

# rows = [msg[i::N]]  ->  msg bit k sits at row k % N, column k // N
bits = "".join(str(M[k % N] >> (k // N) & 1) for k in range(N * N))
print(bytes(int(bits[i:i + 8], 2) for i in range(0, 34 * 8, 8)))
#crypto{there_is_no_spoon_66eff188}
```

## Flag

```text
crypto{there_is_no_spoon_66eff188}
```
