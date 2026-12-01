#!/usr/bin/env python

n, a = (
    int(input()),
    [
        0,
    ]
    + list(map(int, input().split())),
)

ans, inc, dec = [0] * n, -1, 1e7
for i in range(n):
    if inc < a[i] < dec:
        if a[i] < a[i + 1]:
            inc = a[i]
        else:
            dec = a[i]
            ans[i] = 1
    elif inc < a[i]:
        inc = a[i]
    elif dec > a[i]:
        dec = a[i]
        ans[i] = 1
    else:
        print("NO")
        break
else:
    print("YES")
    print(*ans)
