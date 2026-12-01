W, a, b = list(map(int, input().split()))
if W + b < a:
    print((a - (W + b)))
elif b > W + a:
    print((b - (W + a)))
else:
    print((0))
