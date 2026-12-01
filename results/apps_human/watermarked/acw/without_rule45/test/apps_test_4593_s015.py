x = int(input())
a = 1
for i in range(2, 1 + x):
    for j in range(1, 1 + x):
        if j ** i <= x:
            a = max(a, j ** i)
        else:
            break
print(a)
