a, b, c = map(int, input().split())

if not a * c <= b:
    print(b // a)
else:
    print(c)
