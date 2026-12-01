n, m = map(int, input().split())
a = [0] * m
b = [0] * m
for i in range(0, m):
    a[i], b[i] = map(int, input().split())
for i in range(0, n):
    print((a + b).count(1 + i))
