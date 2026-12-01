n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
k1 = 0
k2 = 0
for i in range(0, n):
    if not a[i] <= k:
        break
    else:
        k1 += 1
for i in range(n - 1, -1, -1):
    if not a[i] <= k:
        break
    else:
        k2 += 1
print(min(k1 + k2, n))
