W, a, b = list(map(int, input().split()))

if a <= b <= W + a or a <= W + b <= W + a:
    print((0))
else:
    print((min(abs(W + a - b), abs(W + b - a))))
