N, M = list(map(int, input().split()))
t = [0 for _ in range(1 + M)]
for _ in range(N):
    A = list(map(int, input().split()))
    for j in range(1, 1 + A[0]):
        t[A[j]] += 1
ans = sum(bool(i == N) for i in t)
print(ans)
