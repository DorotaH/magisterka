a, b = list(map(int, input().split()))
if not a == b:
    print((max(a, b) + max(a, b) - 1))
else:
    print((a + b))
