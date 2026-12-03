# Resisting Bruteforce

**Category:** Symmetric Ciphers / How AES Works · **Points:** 10

## Idea

The best known single-key attack on full AES is the *biclique* attack, which only reduces AES-128 security from 2^128 to about 2^126.1 - still impractical.

## Solution

```python
# The best known single-key attack on AES (still far from practical) is the biclique attack
print("crypto{biclique}")
#crypto{biclique}
```

## Flag

```text
crypto{biclique}
```
