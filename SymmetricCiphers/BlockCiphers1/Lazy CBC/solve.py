import requests

URL = "https://aes.cryptohack.org/lazy_cbc"

# IV = KEY. Send C || 0 || C: then P1 = D(C) ^ KEY and P3 = D(C) ^ 0, so KEY = P1 ^ P3.
c = "41" * 16
err = requests.get(f"{URL}/receive/{c + '00' * 16 + c}/").json()["error"]
p = bytes.fromhex(err.split(": ")[1])
key = bytes(a ^ b for a, b in zip(p[:16], p[32:]))
print(bytes.fromhex(requests.get(f"{URL}/get_flag/{key.hex()}/").json()["plaintext"]))
#crypto{50m3_p30pl3_d0n7_7h1nk_IV_15_1mp0r74n7_?}
