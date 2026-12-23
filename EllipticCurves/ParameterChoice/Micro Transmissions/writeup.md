# Micro Transmissions

**Category:** Elliptic Curves / Parameter Choice · **Points:** 120

**Challenge files:** [`output.txt`](output.txt), [`source.sage`](source.sage)

## Idea

The private keys are only 64-bit. The curve order has enough small prime factors that their product exceeds 2^64, so Pohlig-Hellman restricted to those factors fully recovers the key. Fix the point-lift sign (take the key < 2^64), then compute the shared secret and decrypt.

## Solution

```python
from sage.all import *
import hashlib
from Crypto.Cipher import AES

p = 99061670249353652702595159229088680425828208953931838069069584252923270946291
E = EllipticCurve(GF(p), [1, 4])
G = E.lift_x(GF(p)(43190960452218023575787899214023014938926631792651638044680168600989609069200))
A = E.lift_x(GF(p)(87360200456784002948566700858113190957688355783112995047798140117594305287669))
B = E.lift_x(GF(p)(6082896373499126624029343293750138460137531774473450341235217699497602895121))

# private keys are only 64-bit: Pohlig-Hellman over the small factors (product > 2^64) suffices
n = G.order()
m = 1
for q, e in factor(n):
    if q < 2**40:
        m *= q**e
Gs, As = (n // m) * G, (n // m) * A
nA = int(discrete_log(As, Gs, ord=m, operation='+'))
if nA >= 2**64:                 # A was lifted with the opposite sign -> take the small key
    nA = m - nA
shared = (nA * B).xy()[0]
key = hashlib.sha1(str(shared).encode()).digest()[:16]
iv = bytes.fromhex("ceb34a8c174d77136455971f08641cc5")
ct = bytes.fromhex("b503bf04df71cfbd3f464aec2083e9b79c825803a4d4a43697889ad29eb75453")
print(AES.new(key, AES.MODE_CBC, iv).decrypt(ct))
#crypto{d0nt_l3t_n_b3_t00_sm4ll}
```

## Flag

```text
crypto{d0nt_l3t_n_b3_t00_sm4ll}
```
