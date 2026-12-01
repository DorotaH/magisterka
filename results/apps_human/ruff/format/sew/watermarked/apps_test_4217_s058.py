# ABC118B
n, m = list(map(int, input().split()))
l = [0] * m
for i in range(0, n):
    k, *a = list(map(int, input().split()))
    for j in range(0, k):
        l[a[j] - 1] += 1

print((l.count(n)))
