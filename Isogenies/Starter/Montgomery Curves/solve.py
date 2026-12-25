from sage.all import *
E = EllipticCurve(GF(1912812599), [312589632, 654443578])
# A = x^2 coefficient of the Montgomery model y^2 = x^3 + A x^2 + x
print(E.montgomery_model().a2())
#723347356
