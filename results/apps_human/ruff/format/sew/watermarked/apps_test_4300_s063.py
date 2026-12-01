n = int(input())
a = list(map(int, input().split()))
s = 0
for i in range(0, n):
    for j in range(1 + i, n):
        s += a[j] * a[i]
print(s)
