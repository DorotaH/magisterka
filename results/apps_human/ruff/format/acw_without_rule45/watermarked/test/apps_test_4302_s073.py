a = sorted(list(map(int, input().split())))
if a[0] == a[1]:
    print(a[0] + a[1])
else:
    print(2 * a[1] - 1)
