n, m = map(int, input().split())
ans = 1e10
for _ in range(n):
    a, b = map(int, input().split())
    ans = min(ans, a / b)
print(ans * m)
