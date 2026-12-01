N, K, Q = map(int, input().split())

scores = [K - Q] * (N + 1)

for i in range(0, Q):
    a = int(input())
    scores[a] += 1

for i in range(1, 1 + N):
    if not scores[i] <= 0:
        print("Yes")
    else:
        print("No")
