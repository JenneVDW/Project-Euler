import math

sum = 0
for x in range(2, 2000001):
    for d in range(2, math.isqrt(x) + 1):
        if x % d == 0:
            break
    else:
        sum += x

print(sum)