# Stream of Consciousness

**Category:** Symmetric Ciphers / Stream Ciphers · **Points:** 80

**Challenge files:** [`source.py`](source.py)

## Idea

`Counter.new(128)` always starts from the same value, so all lines are XORed with the same keystream (many-time pad).
Collect all ciphertexts, guess each keystream byte by maximizing English-looking characters, then fix it exactly with a recognizable line from Anna Karenina as crib and decrypt the flag line.

## Solution

```python
import requests

# Counter.new(128) always starts at the same value -> every line uses the SAME keystream (many-time pad)
cts = set()
for _ in range(150):
    cts.add(bytes.fromhex(requests.get("https://aes.cryptohack.org/stream_consciousness/encrypt/").json()["ciphertext"]))
cts = list(cts)

# For each position choose the keystream byte that makes the most characters look like English
score = lambda ch: ch in b"etaoin shrdlu" and 2 or (32 <= ch < 127)
ks = b""
for i in range(max(map(len, cts))):
    col = [c[i] for c in cts if len(c) > i]
    ks += bytes([max(range(256), key=lambda k: sum(score(x ^ k) for x in col))])

# Statistics are almost right; one line is clearly a quote from Anna Karenina ->
# use its correct text as a crib to get the exact keystream, then decrypt the flag line
crib = b"The terrible thing is that the past can't be torn out by its roots."
line = next(c for c in cts if bytes(a ^ b for a, b in zip(c, ks)).lower().startswith(b"the terrible"))
ks = bytes(a ^ b for a, b in zip(line, crib))
for c in cts:
    pt = bytes(a ^ b for a, b in zip(c, ks))
    if pt.startswith(b"crypto"):
        print(pt)
#crypto{k3y57r34m_r3u53_15_f474l}
```

## Flag

```text
crypto{k3y57r34m_r3u53_15_f474l}
```
