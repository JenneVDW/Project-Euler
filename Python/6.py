x = 1
sum = 0
sum_squares = 0
while x < 101:
    sum += x
    sum_squares += x ** 2
    x += 1
print(sum ** 2 - sum_squares)