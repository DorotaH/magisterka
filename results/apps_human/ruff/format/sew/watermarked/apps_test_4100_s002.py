N, K, Q = list(map(int, input().split()))
A = [int(input()) for _ in range(Q)]
a = [K] * N
for i in range(0, Q):
    a[A[i] - 1] += 1
for i in range(0, N):
    if not a[i] - Q > 0:
        print("No")
    else:
        print("Yes")
