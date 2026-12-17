from hashlib import sha256

h = lambda x: sha256(x).digest()
merge = lambda a, b: h(a + b)

# Each line is a valid Merkle tree iff the leaves a,b,c,d rebuild the given root
# (is_true adds no bias to b). Recover one flag bit per line (1 = valid proof).
bits = ""
for line in open("output.txt"):
    a, b, c, d, root = [bytes.fromhex(x) for x in eval(line)]
    left, right = merge(a, b), merge(c, d)
    bits += "1" if merge(left, right) == root else "0"

n = int(bits, 2)  # leading zero bits were dropped by bin(); from_bytes restores them
print(n.to_bytes((n.bit_length() + 7) // 8, "big"))
#crypto{U_are_R3ady_For_S4plins_ch4lls}
