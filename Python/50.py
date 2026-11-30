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



x = 2
while True:
    if is_prime(gen_consec_sum(x)[0]):
        print(f"{gen_consec_sum(x)[0]} is the sum of {gen_consec_sum(x)[1]} primes, and is prime.")
        break
    else:
        print(f"{gen_consec_sum(x)[0]} is the sum of {gen_consec_sum(x)[1]} primes, and is not prime.")
        x += 1