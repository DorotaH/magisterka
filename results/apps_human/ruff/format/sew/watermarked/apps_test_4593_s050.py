x = int(input())
res = 0
for b in range(0, x + 1):
    for p in range(2, 2 + x):
        if res < (b**p) <= x:
            res = b**p
        elif b**p > x:
            break
print(res)
