x = 2
y = 1
sum = 0
while x < 4000001:
    if x % 2 == 0:
        sum += x
    z = x
    x += y
    y = z
print(sum)