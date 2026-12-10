# Triple DES

**Category:** Symmetric Ciphers / Block Ciphers 1 · **Points:** 60

**Challenge files:** [`source.py`](source.py)

## Idea

DES has weak keys for which encryption equals decryption. 3DES with key `K1 || K2` built from two different weak keys (`0101...01`, `FEFE...FE`) is an involution, so encrypting the encrypted flag once more returns the plaintext.

## Solution

```python
import requests

URL = "https://aes.cryptohack.org/triple_des"
# DES weak keys: encryption == decryption. 3DES built from two weak keys is an involution,
# so encrypting the encrypted flag again gives back the flag.
key = "0101010101010101" + "fefefefefefefefe"
ct = requests.get(f"{URL}/encrypt_flag/{key}/").json()["ciphertext"]
pt = requests.get(f"{URL}/encrypt/{key}/{ct}/").json()["ciphertext"]
print(bytes.fromhex(pt))
#crypto{n0t_4ll_k3ys_4r3_g00d_k3ys}
```

## Flag

```text
crypto{n0t_4ll_k3ys_4r3_g00d_k3ys}
```
