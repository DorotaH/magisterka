n, m = list(map(int, input().split()))
ip = list(map(int, input().split()))
ans = 0
for _ in range(m):
    a, b = list(map(int, input().split()))
    a -= 1
    b -= 1
    s = sum(ip[j] for j in range(a, 1 + b))
    if s > 0:
        ans += s
print(ans)
