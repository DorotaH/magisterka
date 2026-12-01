N, M = [int(x) for x in input().split()]
Like = []
for _ in range(M + 1):
    Like.append(0)
for i in range(0, N):
    KA = [int(x) for x in input().split()]
    for j in range(1, 1 + KA[0]):
        Like[KA[j]] += 1
ans = 0
for i in range(0, M + 1):
    if N == Like[i]:
        ans += 1
print(ans)
