W, a, b = map(int, input().split())
if W + b < a:
    print(a - (W + b))
elif W + a < b:
    print(b - (W + a))
else:
    print(0)
