W, a, b = list(map(int, input().split()))

if (a <= b <= W + a) or (a <= W + b <= W + a):
    print((0))
    return

if W + a < b:
    print((b - (W + a)))
    return
else:
    print((a - (W + b)))
