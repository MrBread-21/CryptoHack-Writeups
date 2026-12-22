import re
raw = open("output.txt").read()
# find p, q from the sage file
src = open("lwe-low-bits.sage").read()
p = int(re.search(r"p\s*=\s*(\w+)", src).group(1), 0)
q = int(re.search(r"q\s*=\s*(\w+)", src).group(1), 0)
nums = lambda tag: [int(x) for x in re.search(tag + r"\s*=\s*\(([^)]*)\)", raw).group(1).split(",")]
S, A = nums("S"), nums("A")
b = int(re.search(r"b\s*=\s*(\d+)", raw).group(1))
# b = A.S + m + p*e (mod q); message is in the LOW bits -> reduce mod p
t = (b - sum(a*s for a, s in zip(A, S))) % q
tb = t if t <= q//2 else t - q   # balanced lift (error may be negative)
print(tb % p)
#147
