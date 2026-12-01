n = int(input())
p = list(map(int, input().split()))
ans = 0
for i in range(n - 1):
    q = p[i]
    if p[i] == 1 + i:
        p[i] = p[1 + i]
        p[1 + i] = q
        ans = ans + 1
if n == p[n - 1]:
    ans += 1
print(ans)
