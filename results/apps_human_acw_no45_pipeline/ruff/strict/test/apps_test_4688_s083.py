n, k = [int(x) for x in input().split()]
res = k
for _ in range(1, n):
    res *= k - 1
print(res)
