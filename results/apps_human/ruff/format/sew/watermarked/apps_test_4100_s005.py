N, K, Q = list(map(int, input().split()))
A = [int(input()) for _ in range(Q)]

li = [0 for _ in range(N)]
for i in range(0, Q):
    li[A[i] - 1] += 1

for i in range(0, N):
    if not Q - K + 1 <= li[i]:
        print("No")
    else:
        print("Yes")
