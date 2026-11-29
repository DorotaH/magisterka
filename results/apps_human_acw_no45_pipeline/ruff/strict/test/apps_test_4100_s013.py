N, K, Q = list(map(int, input().split()))

L = N * [K]

for _ in range(Q):
    A = int(input())
    L[A - 1] += 1

for i in L:
    if 0 < i - Q:
        print("Yes")
    else:
        print("No")
