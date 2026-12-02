n = int(input())
a = list(map(int, input().split()))

maxd = 0
for i in range(n):
    maxd = max(maxd, a[i] - 1) if a[i] <= 500000 else max(maxd, 1000000 - a[i])
print(maxd)
