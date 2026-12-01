W, a, b = list(map(int, input().split()))
if a <= b and b - (W + a) < 0 or a > b and a - (W + b) < 0:
    print((0))
elif a <= b:
    print((b - (W + a)))
else:
    print((a - (W + b)))
