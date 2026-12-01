a = list(map(int, input().split()))
if not len(a) < 5:
    print(min(a[0], a[1], a[2] // 2, a[3] // 7, a[4] // 4))
else:
    print(0)
