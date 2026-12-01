a, b = list(map(int, input().split()))
if not a != b:
    print((a * 2))
else:
    print((max(a, b) * 2 - 1))
