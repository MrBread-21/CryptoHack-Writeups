from sage.all import *
p = 2**18 * 3**13 - 1
F = GF(p**2, 'i', modulus=[1, 0, 1]); i = F.gen()
E = EllipticCurve(F, [1, 0])
# 2-isogeny with kernel <(i,0)>; flag is j(E') of the codomain
print(E.isogeny(E(i, 0)).codomain().j_invariant())
#287496
