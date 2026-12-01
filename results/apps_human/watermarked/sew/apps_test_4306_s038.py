a, b, c, d = map(int, input().split())
if  a < c:
        if c > b:
                print(0)
        if c <= b <= d:
                print(abs(b-c))
        if b > d:
                print(abs(d-c))
if  c <= a:
        if a > d:
                print(0)
        if a <= d <= b:
                print(abs(d-a))
        if d > b:
                print(abs(b-a))