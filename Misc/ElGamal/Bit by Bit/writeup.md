# Bit by Bit

**Category:** Misc / ElGamal · **Points:** 100

**Challenge files:** [`output.txt`](output.txt), [`source.py`](source.py)

## Idea

Each flag bit is encrypted as `me = padding << (1 + bit)` (operator precedence!), i.e. a power of two whose exponent parity depends on the bit. Since g and the public keys are quadratic residues, the ElGamal mask s is a QR, so the Legendre symbol of c2 equals `(2/q)^exp`. With `(2/q) = -1`, a non-residue c2 means bit 0 and a residue means bit 1.

## Solution

```python
import re
from Crypto.Util.number import long_to_bytes

q = 117477667918738952579183719876352811442282667176975299658506388983916794266542270944999203435163206062215810775822922421123910464455461286519153688505926472313006014806485076205663018026742480181999336912300022514436004673587192018846621666145334296696433207116469994110066128730623149834083870252895489152123
g = 104831378861792918406603185872102963672377675787070244288476520132867186367073243128721932355048896327567834691503031058630891431160772435946803430038048387919820523845278192892527138537973452950296897433212693740878617106403233353998322359462259883977147097970627584785653515124418036488904398507208057206926

lines = open("output.txt").read()
hs = [int(x, 16) for x in re.findall(r"public_key=0x([0-9a-f]+)", lines)]
c2s = [int(x, 16) for x in re.findall(r"c2=0x([0-9a-f]+)", lines)]
leg = lambda a: pow(a, (q - 1) // 2, q)
# g and public keys are quadratic residues, so s = h^y is a QR and contributes nothing.
# me = padding << (1 + bit) = 2^(8e+1+bit); with (2/q) = -1, (c2/q) = (-1)^(8e+1+bit).
# -> bit 0 gives an odd exponent (c2 is a non-residue), bit 1 gives a residue.
assert leg(2) == q - 1 and leg(g) == 1
bits = [0 if leg(c2) == q - 1 else 1 for c2 in c2s]  # first line is the LSB
m = sum(b << i for i, b in enumerate(bits))
print(long_to_bytes(m))
#crypto{s0m3_th1ng5_4r3_pr3served_4ft3r_encrypti0n}
```

## Flag

```text
crypto{s0m3_th1ng5_4r3_pr3served_4ft3r_encrypti0n}
```
