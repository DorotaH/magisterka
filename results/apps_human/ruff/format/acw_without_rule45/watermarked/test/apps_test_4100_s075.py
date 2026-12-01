N, K, Q = map(int, input().split())
S = [K - Q for _ in range(N)]

for _ in range(Q):
    i = int(input())
    S[i - 1] += 1

for n in S:
    if 0 < n:
        print("Yes")
    else:
        print("No")
