x = int(input())
tmp = 1
for b in range(1, x):
    for  p in  range(2,x):
        if not b**p <= x:
            break
        else:
            tmp = max(tmp, b**p)
print(tmp)

