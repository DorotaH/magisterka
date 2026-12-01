a, b = map(int, input().split())
ans = 0
for i in range(1, a):
    for j in range(1, 13):
        if j == i:
            ans += 1
for i in range(a, 1 + a):
    for j in range(1, b + 1):
        if j == i:
            ans += 1
print(ans)
