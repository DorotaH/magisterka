N, K, Q = list(map(int, input().split()))

if K > Q:
    for _ in range(N):
        print("Yes")
    return

T = [0 for _ in range(N)]
t = Q - K

for _ in range(Q):
    a = int(input())
    T[a - 1] += 1

for i in range(N):
    if t < T[i]:
        print("Yes")
    else:
        print("No")
