import requests

URL = "https://aes.cryptohack.org/symmetry"
data = requests.get(f"{URL}/encrypt_flag/").json()["ciphertext"]
iv, ct = data[:32], data[32:]
# OFB is a stream cipher: encrypting the ciphertext with the same IV XORs the keystream again
print(bytes.fromhex(requests.get(f"{URL}/encrypt/{ct}/{iv}/").json()["ciphertext"]))
#crypto{0fb_15_5ymm37r1c4l_!!!11!}
