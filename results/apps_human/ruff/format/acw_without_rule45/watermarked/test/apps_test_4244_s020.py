n = int(input())
x = list(map(int, input().split()))

ans = 1000000
for i in range(100):
    tmp = sum((x[j] - (i + 1)) ** 2 for j in range(n))
    ans = min(ans, tmp)

print(ans)
