from pwn import remote
import json

exec(open("13406.py").read().split("from utils import listener")[1].split("class Challenge")[0])  # class AES

# The S-box is AFFINE over GF(2) -> the whole cipher is affine:
#   E_K(P) = M*P ^ c_K   with M independent of the key.
# So E_K(P) ^ E_K(P0) = E_0(P) ^ E_0(P0), and E_0 (key = 0) can be inverted with linear algebra.
E0 = lambda p: int.from_bytes(AES(bytes(16)).encrypt(p.to_bytes(16, "big")), "big")
base = E0(0)
cols = [E0(1 << i) ^ base for i in range(128)]  # M * e_i

def solve(y):  # find x with M*x = y  (Gaussian elimination, rows stored as (vector, combination))
    rows = [(cols[i], 1 << i) for i in range(128)]
    basis = {}
    for v, comb in rows:
        for bit in sorted(basis, reverse=True):
            if v >> bit & 1:
                v ^= basis[bit][0]; comb ^= basis[bit][1]
        if v:
            basis[v.bit_length() - 1] = (v, comb)
    x = 0
    for bit in sorted(basis, reverse=True):
        if y >> bit & 1:
            y ^= basis[bit][0]; x ^= basis[bit][1]
    return x

r = remote("socket.cryptohack.org", 13406)
r.recvline()
send = lambda d: (r.sendline(json.dumps(d).encode()), json.loads(r.recvline()))[1]
P0 = 0
C0 = int(send({"option": "encrypt_message", "message": "00" * 16})["encrypted_message"], 16)
ct = bytes.fromhex(send({"option": "encrypt_flag"})["encrypted_flag"])

flag = b""
for i in range(0, len(ct), 16):
    C = int.from_bytes(ct[i:i + 16], "big")
    # M*P = C ^ c_K = C ^ C0 ^ M*P0  ->  P = M^-1 (C ^ C0)  (P0 = 0)
    flag += solve(C ^ C0).to_bytes(16, "big")
print(flag)
#crypto{5b0x_l1n34r17y_15_d35457r0u5}
