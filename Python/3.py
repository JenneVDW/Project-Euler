a = 600851475143
x = 2
while x < a:
    if a % x == 0:
        a /= x
        z = a
        x = 2
    x += 1
print(z)