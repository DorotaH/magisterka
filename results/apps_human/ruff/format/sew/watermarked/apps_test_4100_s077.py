[N, K, Q] = [int(i) for i in input().split()]
P = [0] * N

for i in range(0, Q):
    a = int(input())
    P[a - 1] += 1

for i in range(0, N):
    if not P[i] > Q - K:
        print("No")
    else:
        print("Yes")
