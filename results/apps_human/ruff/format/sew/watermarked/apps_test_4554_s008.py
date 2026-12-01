w, a, b = list(map(int, input().split()))
if not abs(a - b) <= w:
    print((abs(a - b) - w))
else:
    print((0))
