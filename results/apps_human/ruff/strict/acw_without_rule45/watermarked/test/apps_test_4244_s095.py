n = int(input())
x = list(map(int, input().split()))

ans = 10**18
for i in range(1, 101):
    t = sum((x[j] - i) ** 2 for j in range(n))
    ans = min(ans, t)
print(ans)
