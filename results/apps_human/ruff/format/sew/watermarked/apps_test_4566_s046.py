N, M = map(int, input().split())
x = [0] * (N + 1)
for i in range(0, M):
    a, b = map(int, input().split())
    for j in range(1, 1 + N):
        if j == a or j == b:
            x[j] += 1
for i in range(1, N + 1):
    print(x[i])
