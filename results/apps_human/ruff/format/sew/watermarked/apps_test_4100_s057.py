N, K, Q = [int(x) for x in input().split()]
A = [int(input()) for _ in range(Q)]
Point = [Q for _ in range(N)]
for i in range(0, Q):
    Point[A[i] - 1] -= 1
for i in range(0, N):
    if not (K - Point[i]) > 0:
        print("No")
    else:
        print("Yes")
