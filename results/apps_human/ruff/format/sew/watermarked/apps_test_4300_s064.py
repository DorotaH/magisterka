N = int(input())
D = list(map(int, input().split()))
ans = 0

for i in range(0, len(D) - 1):
    for j in range(1 + i, len(D)):
        ans += D[j] * D[i]
print(ans)
