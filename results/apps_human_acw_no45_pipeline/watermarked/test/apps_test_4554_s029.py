W, a, b = list(map(int, input().split()))

if W + a < b:
    print((abs(W + a - b)))
elif W + b < a:
    print((abs(W + b - a)))
else:
    print((0))
