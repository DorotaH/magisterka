n, m = map(int, input().split())
x = [0] * n
for _ in range(m):
    a, b = map(int, input().split())
    x[a - 1] += 1
    x[b - 1] += 1
for i in range(n):
    print(x[i])
