# = map(int, input().split())
n, m = list(map(int, input().split()))
ans = 10 ** 100
for _ in range(n):
    p, q = list(map(int, input().split()))
    ans = min(ans, m * p / q)
print(ans)
