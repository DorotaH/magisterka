N, M = [int(x) for x in input().split()]
Like = [0 for _ in range(1 + M)]
for _ in range(N):
    KA = [int(x) for x in input().split()]
    for j in range(1, KA[0] + 1):
        Like[KA[j]] += 1
ans = sum(bool(Like[i] == N) for i in range(1 + M))
print(ans)
