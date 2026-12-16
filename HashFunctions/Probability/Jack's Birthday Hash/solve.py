# 50% chance that one of n secrets collides with Jack's SPECIFIC 11-bit hash:
# 1 - (1 - 1/2^11)^n >= 0.5
n = 1
while 1 - (1 - 1 / 2 ** 11) ** n < 0.5:
    n += 1
print(n)
#1420
