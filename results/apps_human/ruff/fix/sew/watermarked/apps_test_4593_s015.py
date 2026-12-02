x = int(input())
a = 1
for i in range(2, 1 + x):
    for  j in  range(1, 1 + x):
        if not j ** i <= x:
            break
        else:
            a = max(a, j ** i)
print(a)