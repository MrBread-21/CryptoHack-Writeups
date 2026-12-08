# ECB CBC WTF

**Category:** Symmetric Ciphers / Block Ciphers 1 · **Points:** 55

**Challenge files:** [`source.py`](source.py)

## Idea

The flag is encrypted with CBC but we can decrypt blocks with ECB. CBC decryption is `P_i = D_K(C_i) XOR C_{i-1}` (with `C_0 = IV`), so ECB-decrypt each block and XOR with the previous ciphertext block.

## Solution

```python
import requests

URL = "https://aes.cryptohack.org/ecbcbcwtf"
ct = bytes.fromhex(requests.get(f"{URL}/encrypt_flag/").json()["ciphertext"])
blocks = [ct[i:i + 16] for i in range(0, len(ct), 16)]  # IV, C1, C2, ...

# CBC: P_i = D(C_i) XOR C_{i-1}, and the ECB decrypt oracle gives us D(C_i)
flag = b""
for prev, cur in zip(blocks, blocks[1:]):
    d = bytes.fromhex(requests.get(f"{URL}/decrypt/{cur.hex()}/").json()["plaintext"])
    flag += bytes(a ^ b for a, b in zip(d, prev))
print(flag)
#crypto{3cb_5uck5_4v01d_17_!!!!!}
```

## Flag

```text
crypto{3cb_5uck5_4v01d_17_!!!!!}
```
