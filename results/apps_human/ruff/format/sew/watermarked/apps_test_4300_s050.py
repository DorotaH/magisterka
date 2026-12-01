n = int(input())
d = list(map(int, input().split()))
s = 0
for i in range(0, n - 1):
    for j in range(1 + i, n):
        s += d[j] * d[i]
print(s)
