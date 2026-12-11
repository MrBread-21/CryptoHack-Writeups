# Montgomery's Ladder

**Category:** Elliptic Curves / Side Channels · **Points:** 40

## Idea

Implement Montgomery's binary ladder on Curve25519 (`y^2 = x^3 + 486662x^2 + x`) with the given affine Montgomery addition/doubling formulas.
We first recover `y` for `x = 9` (`p ≡ 5 mod 8`: `y = c^((p+3)/8)`, multiplied by `sqrt(-1) = 2^((p-1)/4)` if needed); each ladder step does one doubling and one addition regardless of the bit.

## Solution

```python
# Curve25519: y^2 = x^3 + A x^2 + x  (B = 1)
p = 2 ** 255 - 19
A, B = 486662, 1

def add(P, Q):
    (x1, y1), (x2, y2) = P, Q
    a = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (B * a * a - A - x1 - x2) % p
    return x3, (a * (x1 - x3) - y1) % p

def double(P):
    x1, y1 = P
    a = (3 * x1 * x1 + 2 * A * x1 + 1) * pow(2 * B * y1, -1, p) % p
    x3 = (B * a * a - A - 2 * x1) % p
    return x3, (a * (x1 - x3) - y1) % p

def ladder(k, P):
    R0, R1 = P, double(P)
    for bit in bin(k)[3:]:  # bits n-2 .. 0
        if bit == "0":
            R0, R1 = double(R0), add(R0, R1)
        else:
            R0, R1 = add(R0, R1), double(R1)
    return R0

x = 9
y = pow(x ** 3 + A * x * x + x, (p + 3) // 8, p)  # p = 5 mod 8 square root
if y * y % p != (x ** 3 + A * x * x + x) % p:
    y = y * pow(2, (p - 1) // 4, p) % p
print(f"crypto{{{ladder(0x1337c0decafe, (x, y))[0]}}}")
#crypto{49231350462786016064336756977412654793383964726771892982507420921563002378152}
```

## Flag

```text
crypto{49231350462786016064336756977412654793383964726771892982507420921563002378152}
```
