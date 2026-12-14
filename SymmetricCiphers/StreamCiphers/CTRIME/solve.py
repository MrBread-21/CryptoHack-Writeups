import requests, string

URL = "https://aes.cryptohack.org/ctrime/encrypt/"
length = lambda pt: len(requests.get(URL + pt.hex() + "/").json()["ciphertext"])

# CRIME: the plaintext is compressed before encryption. If our guess repeats the next
# flag bytes, zlib compresses it better -> shorter ciphertext.
flag = b"crypto{"
chars = (string.ascii_letters + string.digits + "_!?}").encode()
while not flag.endswith(b"}"):
    best = min(chars, key=lambda c: (length((flag + bytes([c])) * 3), c != ord("}")))
    flag += bytes([best])
    print(flag)
#crypto{CRIME_571ll_p4y5}
