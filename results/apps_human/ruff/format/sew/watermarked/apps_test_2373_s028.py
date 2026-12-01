N = int(input())
p = list(map(int, input().split()))

ans = 0
for i in range(N - 1):
    if p[i] == 1 + i:
        p[i], p[1 + i] = p[1 + i], p[i]
        ans = ans + 1

if N == p[N - 1]:
    ans += 1
print(ans)
