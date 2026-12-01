x = int(input())
ans = 1
for p in range(2, 1 + x):
    for b in range(1, 1 + x):
        if b**p <= x:
            ans = max(ans, b**p)
        else:
            break
print(ans)
