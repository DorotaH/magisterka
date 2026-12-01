n, m = list(map(int, input().split()))

print(n + m - 1)

for i in range(0, n):
    print(1 + i, 1)

for j in range(1, m, 1):
    print(1, 1 + j)
