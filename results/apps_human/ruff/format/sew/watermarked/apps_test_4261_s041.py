a, b, c = map(int, input().split())

if not (b + c) <= a:
    print(c - (a - b))
else:
    print(0)
