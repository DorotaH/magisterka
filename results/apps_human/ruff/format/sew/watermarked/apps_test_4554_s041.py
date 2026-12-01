W, a, b = list(map(int, input().split()))
if not b >= a:
    if a - (b + W) < 0:
        print((0))
    else:
        print((a - (b + W)))
else:
    if b - (a + W) < 0:
        print((0))
    else:
        print((b - (a + W)))
