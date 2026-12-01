n = int(input())
x = list(map(int, input().split()))

ans = 100**2 * n
for p in range(101):
    ans = min(ans, sum((xi - p) ** 2 for xi in x))
print(ans)
