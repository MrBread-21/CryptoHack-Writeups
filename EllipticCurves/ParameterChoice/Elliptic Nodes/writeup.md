# Elliptic Nodes

**Category:** Elliptic Curves / Parameter Choice · **Points:** 150

**Challenge files:** [`output.txt`](output.txt), [`source.py`](source.py)

## Idea

The curve is singular (discriminant 0). Recover `a,b` from two known points, find the cubic's double root, and map the non-singular points of the node to `F_p*` via `(Y+uX)/(Y-uX)` where `u = sqrt(3·x0)`. The ECDLP becomes an ordinary discrete log in `F_p*` (p-1 smooth); the exponent is `bytes_to_long(FLAG)`.

## Solution

```python
from sage.all import *
from Crypto.Util.number import long_to_bytes

p = 4368590184733545720227961182704359358435747188309319510520316493183539079703
F = GF(p)
gx, gy = F(8742397231329873984594235438374590234800923467289367269837473862487362482), F(225987949353410341392975247044711665782695329311463646299187580326445253608)
qx, qy = F(2582928974243465355371953056699793745022552378548418288211138499777818633265), F(2421683573446497972507172385881793260176370025964652384676141384239699096612)

# recover a, b of y^2 = x^3 + a x + b from the two known points
a = (gy**2 - qy**2 - gx**3 + qx**3) / (gx - qx)
b = gy**2 - gx**3 - a*gx
assert 4*a**3 + 27*b**2 == 0            # singular curve

# double root x0 of the cubic (sum of roots is 0)
R = PolynomialRing(F, 'x')
x = R.gen()
x0 = [r for r, m in (x**3 + a*x + b).roots() if m == 2][0]
t = 3*x0                                # y^2 = (x-x0)^2 (x - x0 + t)
u = t.sqrt()                            # node -> map to F_p* via (Y+uX)/(Y-uX)

def to_mult(px, py):
    X = px - x0
    return (py + u*X) / (py - u*X)

g, q = to_mult(gx, gy), to_mult(qx, qy)
d = discrete_log(q, g)                  # dlog in F_p* (p-1 smooth)
print(long_to_bytes(int(d)))
#crypto{s1ngul4r_s1mplif1c4t1on}
```

## Flag

```text
crypto{s1ngul4r_s1mplif1c4t1on}
```
