N = int(input())
X = list(map(int, input().split()))

ans = 1e10
for p in range(0, max(X) + 1):
    sum_power = 0
    for i in range(0, N):
        sum_power += pow((X[i] - p), 2)
    if sum_power < ans:
        ans = sum_power

print(ans)
