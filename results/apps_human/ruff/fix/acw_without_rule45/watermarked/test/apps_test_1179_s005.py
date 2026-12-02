n, k = map(int, input().split())
a = list(map(int, input().split()))
l, r = 0, n
while (r - l > 1):
    m = (l + r) // 2
    s = m * (1 + m) // 2
    if (k > s):
        l = m
    else:
        r = m
k -= l * (l + 1) // 2
print(a[k - 1])
