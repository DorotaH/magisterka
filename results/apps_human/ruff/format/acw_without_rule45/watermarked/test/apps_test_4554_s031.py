W, a, b = map(int, input().split())
if a - W <= b <= W + a:
    print(0)
elif W + b < a:
    print(a - (W + b))
else:
    print(b - (W + a))
