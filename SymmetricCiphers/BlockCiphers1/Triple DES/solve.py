import requests

URL = "https://aes.cryptohack.org/triple_des"
# DES weak keys: encryption == decryption. 3DES built from two weak keys is an involution,
# so encrypting the encrypted flag again gives back the flag.
key = "0101010101010101" + "fefefefefefefefe"
ct = requests.get(f"{URL}/encrypt_flag/{key}/").json()["ciphertext"]
pt = requests.get(f"{URL}/encrypt/{key}/{ct}/").json()["ciphertext"]
print(bytes.fromhex(pt))
#crypto{n0t_4ll_k3ys_4r3_g00d_k3ys}
