n, m = map(int, input().split())
ans = float('inf')
for _ in range(n):
    a, b = map(int, input().split())
    ans = min(ans, (a / b) * m)
print(ans)
