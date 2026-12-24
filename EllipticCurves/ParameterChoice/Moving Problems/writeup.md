# Moving Problems

**Category:** Elliptic Curves / Parameter Choice · **Points:** 150

**Challenge files:** [`output.txt`](output.txt), [`source.sage`](source.sage)

## Idea

The curve has a small embedding degree, so the MOV attack transfers the ECDLP into `F_{p^k}*` via the Weil pairing. Pair the generator and Alice's key with a point of the right order, take the discrete log in the finite field, then compute the shared secret and decrypt.

## Solution

```python
from sage.all import *
import hashlib
from Crypto.Cipher import AES

p = 1331169830894825846283645180581
E = EllipticCurve(GF(p), [-35, 98])
G = E(479691812266187139164535778017, 568535594075310466177352868412)
A = E(1110072782478160369250829345256, 800079550745409318906383650948)   # Alice public
B = E(1290982289093010194550717223760, 762857612860564354370535420319)   # Bob public

n = G.order()
# find the embedding degree k (smallest with n | p^k - 1)
k = 1
while (p**k - 1) % n != 0:
    k += 1
Ek = E.base_extend(GF(p**k))
Gk, Ak = Ek(G), Ek(A)
# MOV: map to F_{p^k}* via the Weil pairing with a random point of order n
while True:
    T = Ek.random_point()
    T = (T.order() // gcd(T.order(), n)) * T
    if T.order() % n == 0:
        T = (T.order() // n) * T
    if T.order() == n:
        break
u = Gk.weil_pairing(T, n)
v = Ak.weil_pairing(T, n)
nA = v.log(u)                      # DLP now in the finite field F_{p^k}*
shared = (nA * B).xy()[0]
key = hashlib.sha1(str(shared).encode()).digest()[:16]
iv = bytes.fromhex("eac58c26203c04f68d63dc2c58d79aca")
ct = bytes.fromhex("bb9ecbd3662d0671fd222ccb07e27b5500f304e3621a6f8e9c815bc8e4e6ee6ebc718ce9ca115cb4e41acb90dbcabb0d")
print(AES.new(key, AES.MODE_CBC, iv).decrypt(ct))
#crypto{MOV_attack_on_non_supersingular_curves}
```

## Flag

```text
crypto{MOV_attack_on_non_supersingular_curves}
```
