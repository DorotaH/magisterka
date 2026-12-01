a, b, c = map(int, input().split())

if not c >= a - b:
    print(0)
else:
    print(c - (a - b))
