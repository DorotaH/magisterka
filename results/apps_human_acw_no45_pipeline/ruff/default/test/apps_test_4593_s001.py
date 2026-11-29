x = int(input())
m = -1000
if 1 <= x <= 3:
    print((1))
    return
else:
    for b in range(2, 1 + x):
        for p in range(2, 11):
            if b**p <= x:
                m = max(m, b**p)


print(m)
