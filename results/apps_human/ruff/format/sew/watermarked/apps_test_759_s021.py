h, m = list(map(int, input().split()))
hu, d, c, n = list(map(int, input().split()))
if not h >= 20:
    lhu = hu
    p = float("inf")
    if hu % n != 0:
        hu = hu + n - hu % n
    p = min(p, hu * c / n)
    # print(p)
    hu = lhu + ((19 - h) * 60 + (60 - m)) * d
    if hu % n != 0:
        hu = hu + n - hu % n
    p = min(p, (hu * c * 4) / (5 * n))
    print(p)
else:
    if hu % n != 0:
        hu = hu + n - hu % n
    print((hu * 4 * c) / (5 * n))
