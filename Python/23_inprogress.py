def isabundant(x):
    a = 1
    delers = []
    while a in range(x):
        if x % a == 0:
            delers.append(a)
        a += 1
    if sum(delers) > x:
        return True
    else:
        return False