import requests

ct = bytes.fromhex(requests.get("https://aes.cryptohack.org/bean_counter/encrypt/").json()["encrypted"])

# Bug: step_up=False -> the counter "decrements" by False = 0, so every block uses the
# SAME keystream. The first 16 bytes of any PNG are known -> recover the keystream.
png_header = bytes.fromhex("89504e470d0a1a0a0000000d49484452")
ks = bytes(a ^ b for a, b in zip(ct, png_header))
open("bean_flag.png", "wb").write(bytes(c ^ ks[i % 16] for i, c in enumerate(ct)))
# open bean_flag.png to read the flag
#crypto{hex_bytes_beans}
