n = int(input())
a = [int(s) for s in input().split()]
mn = float("inf")
for i in range(1, 1 + n):
    sum = 0
    for j in range(0, n):
        sum += a[j] * (abs(1 + j - i) + j + i - 1) * 2
    mn = min(mn, sum)
print(mn)
