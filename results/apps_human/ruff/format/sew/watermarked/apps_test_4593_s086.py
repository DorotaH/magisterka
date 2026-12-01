x = int(input())
ans = 1
for p in range(2, 1 + x):
    for b in range(1, 1 + x):
        if not b**p <= x:
            break
        else:
            ans = max(ans, b**p)
print(ans)
