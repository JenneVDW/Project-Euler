import math

def is_prime(x):
    for a in range(2, math.isqrt(x) + 1):
        if x % a == 0:
            return False
    return True

def prime_sum(x, y):
    sum = 0
    terms = 0
    for a in range(x, y + 1):
        if is_prime(a):
            sum += a
            terms += 1
    return (sum, terms)

def gen_consec_sum(x):
    a = 0
    while a < 1000000:
        b = prime_sum(x, a)
        c = prime_sum(x, a - 1)
        if b[0] < 1000000:
            a += 1
        else:
            return c

a = 2
primes = []
while len(primes) < 100:
    for b in range(2, math.isqrt(a) + 1):
        if a % b == 0:
            break
    else:
        primes.append(a)
    a += 1

n = 0
x = gen_consec_sum(2)
y = x[0]
z = x[1]
while True:
    if is_prime(y):
        print(f"{y} is the sum of {z} primes, and is prime.")
        break
    else:
        print(f"{y} is the sum of {z} primes, and is not prime.")
        y -= primes[n]
        z -= 1
        n += 1