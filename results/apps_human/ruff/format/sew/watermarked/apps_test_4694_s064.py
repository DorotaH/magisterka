# ABC064B
n = int(input())
a = sorted(list(map(int, input().split())))
ans = 0
for i in range(n - 1):
    ans += a[1 + i] - a[i]
print(ans)
