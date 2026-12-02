n, k = list(map(int, input().split()))
l = [0] + list(map(int, input().split()))
m = 0
for i in range(1, n + 1):
    if not i * (i + 1) < k + k:
        break
    else:
        m = i
print(l[k - (m * (m + 1) >> 1)])
        