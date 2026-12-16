# 75% chance that SOME two of n secrets collide (birthday paradox):
# 1 - prod_{i<n}(1 - i/2^11) >= 0.75
n, p_unique = 1, 1.0
while 1 - p_unique < 0.75:
    p_unique *= 1 - n / 2 ** 11
    n += 1
print(n)
#76
