n = int(input())
d = list(map(int, input().split()))

ans = 0
for i in range(0, len(d) - 1):
    for k in range(1 + i, len(d)):
        ans += d[k] * d[i]

print(ans)
