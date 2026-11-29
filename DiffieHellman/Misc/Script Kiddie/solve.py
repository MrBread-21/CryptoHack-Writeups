import sys
sys.path.append("../../Starter/Deriving Symmetric Keys")
from decrypt import decrypt_flag

exec(open("output.txt").read().replace(":", " ="))  # p, g, A, B, iv, encrypted_flag

# The script uses ^ (XOR!) instead of pow, and % binds tighter: B = g ^ (b % p)
b = B ^ g
shared = A ^ b
print(decrypt_flag(shared, iv, encrypted_flag))
#crypto{b3_c4r3ful_w1th_y0ur_n0tati0n}
