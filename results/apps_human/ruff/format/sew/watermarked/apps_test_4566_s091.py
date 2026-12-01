n, m = map(int, input().split())
x = [0] * n
for i in range(0, m):
    a, b = map(int, input().split())
    x[a - 1] += 1
    x[b - 1] += 1
for i in range(0, n):
    print(x[i])
