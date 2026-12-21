import re

p, q = 257, 0x10001
delta = round(q / p)
raw = open("output.txt").read()
nums = lambda tag: [int(x) for x in re.search(tag + r"\s*=\s*\(([^)]*)\)", raw).group(1).split(",")]
S = nums("S")
A = nums("A")
b = int(re.search(r"b\s*=\s*(\d+)", raw).group(1))

# b = A.S + m*delta + e (mod q); recover m*delta + e then round away the error
t = (b - sum(a * s for a, s in zip(A, S))) % q
m = round(t / delta)
print(m)
#201
