n = int(input())
a = [*map(int, input().split())]
ans = 0
for i in range(0, n):
    for j in range(1 + i, n):
        ans += a[j] * a[i]
print(ans)
