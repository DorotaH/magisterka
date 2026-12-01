N, K, Q = map(int, input().split())

getp = [0 for _ in range(N)]
for _ in range(0, Q):
    A = int(input())
    getp[A - 1] += 1

for i in range(0, N):
    if not K - Q + getp[i] > 0:
        print("No")
    else:
        print("Yes")
