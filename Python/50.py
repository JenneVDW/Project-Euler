import math

def is_prime(x):
    for a in range(2, math.isqrt(x) + 1):
        if x % a == 0 or x == 1:
            return False
    return True

def prime_sum(x):
    sum = 0
    for a in range(x + 1):
        if is_prime(a):
            sum += a
    return sum

x = 0
while x < 1000000:
    a = prime_sum(x)
    if a < 1000000:
        if is_prime(a):
            print(a)
        x += 1