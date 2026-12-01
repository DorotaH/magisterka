N, K, Q = list(map(int, input().split()))

if Q < K:
    for i in range(0, N):
        print("Yes")
    return

T, t = [0 for i in range(N)], Q - K

for i in range(0, Q):
    a = int(input())
    T[a - 1] += 1

for i in range(0, N):
    if t < T[i]:
        print("Yes")
    else:
        print("No")
