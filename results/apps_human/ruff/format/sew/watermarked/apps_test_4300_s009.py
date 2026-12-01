N = int(input())
D = list(map(int, input().split()))

ans = 0
for i in range(0, N):
    for j in range(1 + i, N):
        ans += D[j] * D[i]
print(ans)
