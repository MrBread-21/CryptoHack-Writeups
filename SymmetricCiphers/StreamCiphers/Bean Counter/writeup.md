# Bean Counter

**Category:** Symmetric Ciphers / Stream Ciphers · **Points:** 60

**Challenge files:** [`bean_flag.png`](bean_flag.png), [`source.py`](source.py)

## Idea

The custom counter never changes (`step_up=False`, so it decrements by `False = 0`): every block uses the same 16-byte keystream.
The first 16 bytes of a PNG file are fixed, so XOR them with the first ciphertext block to get the keystream, decrypt the whole image and read the flag.

## Solution

```python
import requests

ct = bytes.fromhex(requests.get("https://aes.cryptohack.org/bean_counter/encrypt/").json()["encrypted"])

# Bug: step_up=False -> the counter "decrements" by False = 0, so every block uses the
# SAME keystream. The first 16 bytes of any PNG are known -> recover the keystream.
png_header = bytes.fromhex("89504e470d0a1a0a0000000d49484452")
ks = bytes(a ^ b for a, b in zip(ct, png_header))
open("bean_flag.png", "wb").write(bytes(c ^ ks[i % 16] for i, c in enumerate(ct)))
# open bean_flag.png to read the flag
#crypto{hex_bytes_beans}
```

## Flag

```text
crypto{hex_bytes_beans}
```
