# Dancing Queen

**Category:** Symmetric Ciphers / Stream Ciphers · **Points:** 120

**Challenge files:** [`__pycache__`](__pycache__), [`chacha20.py`](chacha20.py), [`output.txt`](output.txt)

## Idea

This homemade ChaCha20 forgets the final step "add the initial state to the permuted state". So the keystream block is just `rounds(state)`, and every quarter round is invertible.
From the known message we get the first keystream block, run the 10 double rounds backwards (inverse quarter rounds in reverse order) to get the initial state, which contains the key. Then decrypt the flag with `iv2`.

## Solution

```python
from chacha20 import ChaCha20, bytes_to_words, words_to_bytes, xor, word

exec(open("output.txt").read())  # iv1, iv2, msg_enc, flag_enc
msg = b'Lorem ipsum dolor sit amet, consectetuer adipiscing elit. Aenean commodo ligula.'

# Bug: the keystream is the state AFTER the rounds, without adding the initial state back.
# Every round is invertible, so known plaintext -> keystream -> run the rounds backwards -> key.
ror = lambda x, n: ((x >> n) | (x << (32 - n))) & 0xffffffff

def inv_quarter_round(x, a, b, c, d):
    x[b] = ror(x[b], 7) ^ x[c]; x[c] = word(x[c] - x[d])
    x[d] = ror(x[d], 8) ^ x[a]; x[a] = word(x[a] - x[b])
    x[b] = ror(x[b], 12) ^ x[c]; x[c] = word(x[c] - x[d])
    x[d] = ror(x[d], 16) ^ x[a]; x[a] = word(x[a] - x[b])

def inv_inner_block(s):
    for q in [(3, 4, 9, 14), (2, 7, 8, 13), (1, 6, 11, 12), (0, 5, 10, 15),
              (3, 7, 11, 15), (2, 6, 10, 14), (1, 5, 9, 13), (0, 4, 8, 12)]:
        inv_quarter_round(s, *q)

state = bytes_to_words(xor(msg[:64], bytes.fromhex(msg_enc)[:64]))
for _ in range(10):
    inv_inner_block(state)
key = words_to_bytes(state[4:12])

print(ChaCha20().decrypt(bytes.fromhex(flag_enc), key, bytes.fromhex(iv2)))
#crypto{M1x1n6_r0und5_4r3_1nv3r71bl3!}
```

## Flag

```text
crypto{M1x1n6_r0und5_4r3_1nv3r71bl3!}
```
