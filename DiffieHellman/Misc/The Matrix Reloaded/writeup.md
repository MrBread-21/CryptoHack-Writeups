# The Matrix Reloaded

**Category:** Diffie-Hellman / Misc · **Points:** 100

**Challenge files:** [`flag.enc`](flag.enc), [`generator.txt`](generator.txt), [`matrix_reloaded.sage`](matrix_reloaded.sage), [`matrix_reloaded.zip`](matrix_reloaded.zip), [`output.txt`](output.txt)

## Idea

`G` is not diagonalizable: it has a 2x2 Jordan block with eigenvalue `λ`. For left vectors with `u2*G = λ*u2` and `u1*G = λ*u1 + u2`:
`u2·w = λ^s (u2·v)` and `u1·w = λ^s (u1·v) + s λ^(s-1) (u2·v)`. The first gives `λ^s`, the second gives `s` directly (linear, no discrete log!). Note the AES key is the full 32-byte SHA256 digest.

## Solution

```python
import json
from hashlib import sha256
from Crypto.Cipher import AES
from flint import fmpz_mod_poly_ctx
from sympy import GF
from sympy.polys.matrices import DomainMatrix

P = 13322168333598193507807385110954579994440518298037390249219367653433362879385570348589112466639563190026187881314341273227495066439490025867330585397455471
N = 30
F = GF(P)
G = DomainMatrix([[F(int(x)) for x in row.split()] for row in open("generator.txt").read().split("\n") if row.strip()], (N, N), F)
out = json.load(open("output.txt"))
v, w = [F(x) for x in out["v"]], [F(x) for x in out["w"]]
enc = json.load(open("flag.enc"))

# 1. Find a repeated eigenvalue lam of G (G is not diagonalizable: it has a 2x2 Jordan block)
ctx = fmpz_mod_poly_ctx(P)
charpoly = ctx([int(c) for c in G.charpoly()][::-1])
lam = next(int(r) for r, mult in charpoly.roots() if mult > 1)

# 2. Left vectors with u2*G = lam*u2 and u1*G = lam*u1 + u2  (Jordan chain of G^T)
A = (G - DomainMatrix.eye(N, F) * F(lam)).transpose()
u2 = A.nullspace().to_Matrix().row(0)
aug = DomainMatrix.hstack(A, DomainMatrix.from_Matrix(u2.T).convert_to(F)).rref()[0].to_Matrix()
u1 = [0] * N                                         # particular solution (free variables = 0)
for i in range(N):
    j = next((j for j in range(N) if aug[i, j] != 0), None)
    if j is not None:
        u1[j] = aug[i, N]

dot = lambda a, b: sum(int(x) * int(y) for x, y in zip(a, b)) % P
# 3. u2.w = lam^s u2.v  and  u1.w = lam^s u1.v + s lam^(s-1) u2.v
ls = dot(u2, w) * pow(dot(u2, v), -1, P) % P
s = lam * (dot(u1, w) - ls * dot(u1, v)) * pow(ls * dot(u2, v), -1, P) % P

key = sha256(str(s).encode()).digest()  # [:128] of a 32-byte digest = AES-256 key
print(AES.new(key, AES.MODE_CBC, bytes.fromhex(enc["iv"])).decrypt(bytes.fromhex(enc["ciphertext"])))
#crypto{the_oracle_told_me_about_you_91e019ff}
```

## Flag

```text
crypto{the_oracle_told_me_about_you_91e019ff}
```
