x = int(input())
c = 1
for b in range(1, x):
    for p in range(2, x):
        if not b**p <= x:
            break
        else:
            c = max(c, b**p)
print(c)
