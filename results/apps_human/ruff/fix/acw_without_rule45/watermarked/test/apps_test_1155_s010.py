n, m = list(map(int, input().split()))
a, b = list(map(int, input().split()))
ans = (a / b) * m
for _ in range(1, n):
    a, b = list(map(int, input().split()))
    ans = min(ans, (a / b) * m)
print("%.7f" % ans)
