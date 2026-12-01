a, b, c, d = map(int, input().split())
if a < c:
        if b < c:
                print(0)
        if c <= b <= d:
                print(abs(b - c))
        if b > d:
                print(abs(d - c))
if a >= c:
        if a > d:
                print(0)
        if a <= d <= b:
                print(abs(d - a))
        if b < d:
                print(abs(b - a))
