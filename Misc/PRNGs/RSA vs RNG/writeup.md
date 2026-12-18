# RSA vs RNG

**Category:** Misc / PRNGs · **Points:** 150

**Challenge files:** [`flag.enc`](flag.enc), [`rsa-vs-rng.py`](rsa-vs-rng.py)

## Idea

The two RSA primes are consecutive primes from a 2^512 LCG, so `Q = A^k*P + C_k (mod 2^512)` for a small k. Substituting into `N = P*Q` gives a quadratic `a*P^2 + c*P - N = 0 (mod 2^512)`, solved by bitwise Hensel lifting. Try each k until a root divides N.

## Solution

```python
import json
from Crypto.Util.number import long_to_bytes

MOD = 2 ** 512
A = 2287734286973265697461282233387562018856392913150345266314910637176078653625724467256102550998312362508228015051719939419898647553300561119192412962471189
B = 4179258870716283142348328372614541634061596292364078137966699610370755625435095397634562220121158928642693078147104418972353427207082297056885055545010537
d = json.load(open("flag.enc"))
N, E, ct = d["N"], d["E"], bytes.fromhex(d["ciphertext"])

# Q is the next LCG prime after P: Q = A^k * P + C_k (mod 2^512) for some small k,
# where C_k follows C_1 = B, C_k = A*C_{k-1} + B. Substituting into N = P*Q gives
#   a*P^2 + c*P - N == 0 (mod 2^512),  a = A^k, c = C_k.
# Solve this quadratic mod 2^512 by lifting solutions bit by bit.
def solve_quadratic(a, c):
    sols = [0]
    for bit in range(512):
        m = 1 << (bit + 1)
        nxt = []
        for x in sols:
            for xb in (x, x | (1 << bit)):
                if (a * xb * xb + c * xb - N) % m == 0:
                    nxt.append(xb)
        sols = list(set(nxt))
    return sols

a, c = A, B
for k in range(1, 5000):
    for P in solve_quadratic(a, c):
        if P > 1 and N % P == 0:
            Q = N // P
            dkey = pow(E, -1, (P - 1) * (Q - 1))
            print(long_to_bytes(pow(int.from_bytes(ct, "big"), dkey, N)))
            raise SystemExit
    a, c = A * a % MOD, (A * c + B) % MOD
#crypto{pseudorandom_shamir_adleman}
```

## Flag

```text
crypto{pseudorandom_shamir_adleman}
```
