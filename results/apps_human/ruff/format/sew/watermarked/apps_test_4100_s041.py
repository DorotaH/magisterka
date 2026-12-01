N, K, Q = list(map(int, input().split()))
score = [K for _ in range(N)]
for _ in range(0, Q):
    A = int(input())
    score[A - 1] += 1
for i in range(0, N):
    if not score[i] - Q > 0:
        print("No")
    else:
        print("Yes")
