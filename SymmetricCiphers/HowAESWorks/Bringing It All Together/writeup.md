# Bringing It All Together

**Category:** Symmetric Ciphers / How AES Works · **Points:** 50

**Challenge files:** [`LICENSE`](LICENSE), [`aes_decrypt.py`](aes_decrypt.py)

## Idea

Assemble full AES-128 decryption from the previous pieces: AddRoundKey(K10), then 9 rounds of InvShiftRows, InvSubBytes, AddRoundKey, InvMixColumns, and a final round without InvMixColumns using K0.

## Solution

```python
# Reuse the pieces from the previous challenges
exec(open("../Confusion through Substitution/sbox.py").read().split("state =")[0])  # s_box, inv_s_box
exec(open("../Diffusion through Permutation/diffusion.py").read().replace("???", "pass").split("state =")[0])
exec(open("aes_decrypt.py").read().split("def decrypt")[0])  # key, ciphertext, expand_key

bytes2matrix = lambda t: [list(t[i:i + 4]) for i in range(0, 16, 4)]
matrix2bytes = lambda m: bytes(sum(m, []))
add_round_key = lambda s, k: [[a ^ b for a, b in zip(rs, rk)] for rs, rk in zip(s, k)]
inv_sub_bytes = lambda s: [[inv_s_box[b] for b in row] for row in s]

def inv_shift_rows(s):
    s[0][1], s[1][1], s[2][1], s[3][1] = s[3][1], s[0][1], s[1][1], s[2][1]
    s[0][2], s[1][2], s[2][2], s[3][2] = s[2][2], s[3][2], s[0][2], s[1][2]
    s[0][3], s[1][3], s[2][3], s[3][3] = s[1][3], s[2][3], s[3][3], s[0][3]

def decrypt(key, ciphertext):
    keys = [[list(w) for w in k] for k in expand_key(key)]
    s = add_round_key(bytes2matrix(ciphertext), keys[10])
    for i in range(9, 0, -1):
        inv_shift_rows(s)
        s = add_round_key(inv_sub_bytes(s), keys[i])
        inv_mix_columns(s)
    inv_shift_rows(s)
    s = add_round_key(inv_sub_bytes(s), keys[0])
    return matrix2bytes(s)

print(decrypt(key, ciphertext))
#crypto{MYAES128}
```

## Flag

```text
crypto{MYAES128}
```
