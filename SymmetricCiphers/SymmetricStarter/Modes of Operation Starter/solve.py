import requests

URL = "https://aes.cryptohack.org/block_cipher_starter"
ct = requests.get(f"{URL}/encrypt_flag/").json()["ciphertext"]
pt = requests.get(f"{URL}/decrypt/{ct}/").json()["plaintext"]  # the server decrypts for us
print(bytes.fromhex(pt))
#crypto{bl0ck_c1ph3r5_4r3_f457_!}
