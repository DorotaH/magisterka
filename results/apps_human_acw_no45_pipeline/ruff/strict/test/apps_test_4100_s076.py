N, K, Q = list(map(int, input().split()))
M = [K - Q for _ in range(N)]
for _ in range(Q):
    a = int(input())
    M[a - 1] += 1

for k in range(N):
    if M[k] <= 0:
        print("No")
    else:
        print("Yes")
