N, K, Q = map(int, input().split())
S = [(K - Q) for i in range(N)]

for _ in range(0, Q):
    i = int(input())
    S[i - 1] += 1

for n in S:
    if not n > 0:
        print("No")
    else:
        print("Yes")
