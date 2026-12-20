# since a² + b² = c² and a + b + c = 1000, we get a² + b² = (1000 - a - b)²

for a in range(1, 1001):
    for b in range(a + 1, 1001):
        x = a ** 2 + b ** 2
        y = (1000 - a - b) ** 2
        if x == y:
            a_ = a
            b_ = b
            c_ = 1000 - a - b

print(f"{a_} * {b_} * {c_} = {a_ * b_ * c_}")