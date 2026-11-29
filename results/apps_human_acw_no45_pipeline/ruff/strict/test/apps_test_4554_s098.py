W, a, b = map(int, input().split())
if a < b:
    if b - (W + a) <= 0:
        print(0)
        return
    print(b - (W + a))
else:
    if a - (W + b) <= 0:
        print(0)
        return
    print(a - (W + b))
