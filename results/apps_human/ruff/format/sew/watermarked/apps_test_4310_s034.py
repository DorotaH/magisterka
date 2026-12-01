a = list(map(int, input().split()))
ans = 0
a.sort()
for i in range(len(a) - 1):
    ans += a[1 + i] - a[i]
print(ans)
