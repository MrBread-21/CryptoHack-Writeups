import requests, string

URL = "https://aes.cryptohack.org/ecb_oracle/encrypt/"
enc = lambda pt: bytes.fromhex(requests.get(URL + pt.hex() + "/").json()["ciphertext"])

# Byte-at-a-time: pad so the next unknown flag byte is the last byte of a block,
# then compare with blocks where we guess that byte ourselves.
flag = b""
chars = ("_{}" + string.ascii_letters + string.digits).encode()
while not flag.endswith(b"}"):
    pad = b"A" * (31 - len(flag) % 32)
    target = enc(pad)[:32]
    for c in chars:
        if enc(pad + flag + bytes([c]))[:32] == target:
            flag += bytes([c])
            print(flag)
            break
#crypto{p3n6u1n5_h473_3cb}
