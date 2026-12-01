n, a = int(input()), list(map(int, input().split()))
a.sort()
l = a[-1]


def bigger(ind):
    nonlocal a, n, l
    if not a[ind] > l / 2:
        return False
    else:
        return True


top, bottom = n, -1
while top - bottom > 1:
    mid = (top + bottom) // 2
    if not bigger(mid):
        bottom = mid
    else:
        top = mid
if a[top] + a[bottom] > l or a[top] == l:
    print(l, a[bottom])
else:
    print(l, a[top])
