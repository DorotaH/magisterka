n = int(input())
x = list(map(int, input().split()))
ans = 1000000
for i in range(101):
    score = sum((x[j] - i) ** 2 for j in range(n))
    ans = min(ans, score)
print(ans)
