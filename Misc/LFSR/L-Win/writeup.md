# L-Win

**Category:** Misc / LFSR · **Points:** 120

**Challenge files:** [`lwin.py`](lwin.py), [`output.txt`](output.txt)

## Idea

The 384-bit LFSR state is the flag, with 4 secret taps. Berlekamp-Massey on the 2048 output bits recovers the minimal recurrence; since the feedback polynomial is reversible (constant term 1), run the recurrence backwards past the 16*48 warm-up clocks to recover the original state = flag.

## Solution

```python
from Crypto.Util.number import long_to_bytes

out = [int(c) for c in open("output.txt").read().strip()]

# Berlekamp-Massey over GF(2): find the minimal LFSR recurrence o_n = XOR c_i o_{n-i}
def berlekamp_massey(s):
    C, B = [1], [1]
    L, m, b = 0, 1, 1
    for n in range(len(s)):
        d = s[n]
        for i in range(1, L + 1):
            d ^= C[i] * s[n - i]
        if d == 0:
            m += 1
        elif 2 * L <= n:
            T = C[:]
            C += [0] * (len(B) + m - len(C))
            for i in range(len(B)):
                C[i + m] ^= B[i]
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            C += [0] * (len(B) + m - len(C))
            for i in range(len(B)):
                C[i + m] ^= B[i]
            m += 1
    return C[:L + 1]  # C[0]=1 ; recurrence o_n = XOR_{i>=1} C[i] o_{n-i}

C = berlekamp_massey(out)
L = len(C) - 1  # should be 384
assert C[L] == 1, "not reversible"

# Extend the sequence backwards: o_{n-L} = o_n XOR sum_{i=1..L-1} C[i] o_{n-i}
# prepend bit x so the recurrence holds: x = seq[L-1] XOR sum_{i=1..L-1} C[i] seq[L-1-i]
seq = out[:]
for _ in range(16 * 48):  # undo the 16*len(FLAG) warm-up clocks
    x = seq[L - 1]
    for i in range(1, L):
        x ^= C[i] * seq[L - 1 - i]
    seq.insert(0, x)

bits = seq[:384]  # original state = FLAG
print(long_to_bytes(int("".join(map(str, bits)), 2)))
#crypto{minimal_polynomial_in_an_arbitrary_field}
```

## Flag

```text
crypto{minimal_polynomial_in_an_arbitrary_field}
```
