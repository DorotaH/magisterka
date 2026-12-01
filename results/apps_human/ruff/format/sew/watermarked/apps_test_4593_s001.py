x, m = int(input()), -1000
if not 1 <= x <= 3:
    for b in range(2, x + 1):
        for p in range(2, 11):
            if x >= b**p:
                m = max(m, b**p)
else:
    print((1))
    return


print(m)
