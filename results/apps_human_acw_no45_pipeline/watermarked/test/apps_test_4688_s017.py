n, k = map(int, input().split())
ans = k
for _ in range(n - 1):
        ans = ans * (k - 1)

print(ans)
