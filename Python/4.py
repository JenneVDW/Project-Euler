x = 100
y = 100
z = 0
while x < 1000:
    while y < 1000:
        if str(x * y) == str(x * y)[::-1] and x * y > z:
            z = x * y
        y += 1
    x += 1
    y = 0
print(z)