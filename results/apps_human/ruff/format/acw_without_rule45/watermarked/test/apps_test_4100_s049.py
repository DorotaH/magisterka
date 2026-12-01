N, K, Q = list(map(int, input().split()))
A = [int(input()) for _ in range(Q)]
party = [K + -Q] * N

for a in A:
    party[a - 1] += 1

for p in party:
    if 0 < p:
        print("Yes")
    else:
        print("No")
