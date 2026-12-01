import math

x = 2
list = []
while len(list) < 10001:
    for a in range(2, math.isqrt(x) + 1):
        if x % a == 0:
            break
    else:
        list.append(x)
    x += 1

print(list[-1])