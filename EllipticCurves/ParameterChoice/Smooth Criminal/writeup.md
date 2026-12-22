# Smooth Criminal

**Category:** Elliptic Curves / Parameter Choice · **Points:** 60

**Challenge files:** [`output.txt`](output.txt), [`source.py`](source.py)

## Idea

The curve `y^2 = x^3 + 2x + 3` has a smooth-order group, so the ECDLP falls to Pohlig-Hellman. Recover Alice's private scalar `n` from her public point with `discrete_log`, compute the shared secret `(n·B).x` (Bob's hardcoded key), derive the AES key and decrypt.

## Solution

```python
import hashlib
from Crypto.Cipher import AES
p = 310717010502520989590157367261876774703
E = EllipticCurve(GF(p), [2, 3])
G = E(179210853392303317793440285562762725654, 105268671499942631758568591033409611165)
A = E(280810182131414898730378982766101210916, 291506490768054478159835604632710368904)
B = E(272640099140026426377756188075937988094, 51062462309521034358726608268084433317)
n = G.discrete_log(A)                 # Pohlig-Hellman: order is smooth
shared = (n * B).xy()[0]
key = hashlib.sha1(str(shared).encode()).digest()[:16]
iv = bytes.fromhex("07e2628b590095a5e332d397b8a59aa7")
ct = bytes.fromhex("8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af")
print(AES.new(key, AES.MODE_CBC, iv).decrypt(ct))
#crypto{n07_4ll_curv3s_4r3_s4f3_curv3s}
```

## Flag

```text
crypto{n07_4ll_curv3s_4r3_s4f3_curv3s}
```
