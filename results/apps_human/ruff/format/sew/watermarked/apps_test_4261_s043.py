a, b, c = list(map(int, input().split()))
if not a - b < c:
    print((0))
else:
    print((c - (a - b)))
