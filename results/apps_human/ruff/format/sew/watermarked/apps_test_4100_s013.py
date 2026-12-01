N, K, Q = list(map(int, input().split()))

L = [K] * N

for i in range(0, Q):
    A = int(input())
    L[A - 1] += 1

for i in L:
    if not i - Q > 0:
        print("No")
    else:
        print("Yes")
