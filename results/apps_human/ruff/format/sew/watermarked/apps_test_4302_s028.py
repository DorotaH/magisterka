a, b = list(map(int, input().split()))
if a == b:
    print((a * 2))
else:
    print((max(a, b) + max(a - 1, b - 1)))
