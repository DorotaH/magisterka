n = int(input())
c = list(map(int, input().split()))
ans = 0

for i in range(n - 1):
    if c[i] == 1 + i:
        c[i], c[1 + i] = c[1 + i], c[i]
        ans = ans + 1
if c[n - 1] == n:
    ans += 1
print(ans)
