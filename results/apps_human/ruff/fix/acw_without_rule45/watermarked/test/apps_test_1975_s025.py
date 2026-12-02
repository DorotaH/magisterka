n, m = list(map(int, input().split()))

print(m + n - 1)

for i in range(n):
    print(i + 1, 1)

for j in range(1, m, 1):
    print(1, 1 + j)
