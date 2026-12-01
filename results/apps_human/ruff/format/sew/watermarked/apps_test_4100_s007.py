def inpl():
    return list(map(int, input().split()))


N, K, Q = inpl()
P = [0] * N
for _ in range(0, Q):
    a = int(input())
    P[a - 1] += 1

for p in P:
    if not K - Q + p > 0:
        print("No")
    else:
        print("Yes")
