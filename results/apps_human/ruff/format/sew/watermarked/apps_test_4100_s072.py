N, K, Q = map(int, input().split())
A = [int(input()) for i in range(Q)]
B = [K] * N
p = 0
for i in range(0, Q):
    B[A[i] - 1] += 1
for i in range(0, N):
    if not (B[i] > Q):
        print("No")
    else:
        print("Yes")
