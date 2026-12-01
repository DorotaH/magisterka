n = int(input())
x = list(map(int, input().split()))
ans = 1_000_000
for i in range(0, 101):
    score = 0
    for j in range(0, n):
        score += pow((x[j] - i), 2)
    ans = min(ans, score)
print(ans)
