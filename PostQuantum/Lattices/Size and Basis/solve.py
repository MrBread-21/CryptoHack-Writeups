import math
v = [4, 6, 2, 5]
print(int(math.isqrt(sum(x*x for x in v))) if math.isqrt(sum(x*x for x in v))**2==sum(x*x for x in v) else math.sqrt(sum(x*x for x in v)))
#9
