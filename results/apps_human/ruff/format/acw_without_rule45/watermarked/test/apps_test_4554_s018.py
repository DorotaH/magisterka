W, a, b = list(map(int, input().split()))

if W + a < b:
    print((b - (W + a)))
elif a > W + b:
    print((a - (W + b)))
else:
    print((0))
