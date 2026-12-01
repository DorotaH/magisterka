n = int(input())
D = list(map(int, input().split()))
ans = 0

for i in range(0, n - 1):
    for j in range(1 + i, n):
        ans += D[j] * D[i]

print(ans)
