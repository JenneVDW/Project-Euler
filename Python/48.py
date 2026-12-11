last_digits_sum = 0

for x in range(1, 1001):
    last_digits_sum = (last_digits_sum + x ** x) % 10000000000

print(last_digits_sum)