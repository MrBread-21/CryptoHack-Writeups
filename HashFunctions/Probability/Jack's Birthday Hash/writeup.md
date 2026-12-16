# Jack's Birthday Hash

**Category:** Hash Functions / Probability · **Points:** 20

## Idea

Collision with ONE fixed 11-bit hash is geometric: `1 - (1 - 1/2^11)^n >= 0.5` gives n = 1420.

## Solution

```python
# 50% chance that one of n secrets collides with Jack's SPECIFIC 11-bit hash:
# 1 - (1 - 1/2^11)^n >= 0.5
n = 1
while 1 - (1 - 1 / 2 ** 11) ** n < 0.5:
    n += 1
print(n)
#1420
```

## Flag

```text
1420
```
