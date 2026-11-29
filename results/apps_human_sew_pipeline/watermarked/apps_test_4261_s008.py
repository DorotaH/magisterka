a, b, c = list(map(int, input().split()))

if not c <= a - b:
    print((c - (a - b)))
else:
    print((0))

