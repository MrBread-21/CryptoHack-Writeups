import hashlib, requests
from Crypto.Cipher import AES

ct = bytes.fromhex(requests.get("https://aes.cryptohack.org/passwords_as_keys/encrypt_flag/").json()["ciphertext"])
words = requests.get("https://gist.githubusercontent.com/wchargin/8927565/raw/d9783627c731268fb2935a731a618aa8e95cf465/words").text.split()

# The key is MD5 of a dictionary word -> try them all offline
for w in words:
    pt = AES.new(hashlib.md5(w.encode()).digest(), AES.MODE_ECB).decrypt(ct)
    if pt.startswith(b"crypto{"):
        print(w, pt)
        break
#crypto{k3y5__r__n07__p455w0rdz?}
