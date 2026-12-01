n = int(input())
pt, pa = 0, 0
for _ in range(0, n):
    t, a = tuple(map(int, input().split()))
    l, r = 0, 10**18 + 1
    while (r - l) > 1:
        mid = (l + r) // 2
        if t * mid >= pt and a * mid >= pa:
            r = mid
        else:
            l = mid
    pt, pa = t * r, a * r

print((pt + pa))
