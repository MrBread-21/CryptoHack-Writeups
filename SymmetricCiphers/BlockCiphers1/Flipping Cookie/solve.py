import requests

URL = "https://aes.cryptohack.org/flipping_cookie"
data = bytes.fromhex(requests.get(f"{URL}/get_cookie/").json()["cookie"])
iv, ct = data[:16], data[16:]

# CBC bit flipping: P1 = D(C1) XOR IV, so changing IV changes P1 the same way
old, new = b"admin=False;", b"admin=True;;"
iv = bytes(a ^ b ^ c for a, b, c in zip(iv, old, new)) + iv[len(old):]
print(requests.get(f"{URL}/check_admin/{ct.hex()}/{iv.hex()}/").json())
#crypto{4u7h3n71c4710n_15_3553n714l}
