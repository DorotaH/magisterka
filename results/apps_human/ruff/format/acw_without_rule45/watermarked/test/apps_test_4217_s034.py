N, M = map(int, input().split())
S = set(list(range(1, 1 + M)))

for _ in range(N):
    A = list(map(int, input().split()))
    B = set(A[1:])

    S = S & B
print(len(S))
