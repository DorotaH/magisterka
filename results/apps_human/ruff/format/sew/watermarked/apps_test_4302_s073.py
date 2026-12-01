a = sorted(list(map(int, input().split())))
if not a[0] == a[1]:
    print(a[1] * 2 - 1)
else:
    print(a[0] + a[1])
