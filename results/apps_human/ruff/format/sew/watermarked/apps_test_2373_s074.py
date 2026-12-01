n = int(input())
p = list(map(int, input().split()))

ans = 0
for i in range(n - 1):
    if 1 + i == p[i]:
        p[i], p[1 + i] = p[1 + i], p[i]
        ans = ans + 1
if n == p[-1]:
    ans += 1
print(ans)
