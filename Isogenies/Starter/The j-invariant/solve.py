from sage.all import *
# j-invariant of the supersingular curve
E = EllipticCurve(GF(163), [145, 49])
print(E.j_invariant())
#127
