a, b, c = list(map(int, input().split()))
if not a - b >= c:
    print((c - (a - b)))
else:
    print((0))
