n = int(input())
d = list(map(int, input().split()))

c = 0
for i in range(0, n - 1):
    for j in range(1 + i, n):
        c += d[j] * d[i]
print(c)
