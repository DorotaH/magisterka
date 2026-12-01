n = int(input())
cur = 1 + sum(4 * (i + 1) for i in range(n - 1))
print(cur)
