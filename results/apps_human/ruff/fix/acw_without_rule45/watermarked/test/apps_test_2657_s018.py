n = int(input())
a = list(map(int, input().split()))
a.sort()
l = a[-1]


def bigger(ind):
    nonlocal a, n, l
    return bool(l / 2 < a[ind])


top = n
bottom = -1
while top - bottom > 1:
    mid = (bottom + top) // 2
    if bigger(mid):
        top = mid
    else:
        bottom = mid
if a[top] + a[bottom] > l or a[top] == l:
    print(l, a[bottom])
else:
    print(l, a[top])
