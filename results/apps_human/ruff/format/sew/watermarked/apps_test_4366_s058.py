a, b = map(int, input().split())
if not a + b >= 24:
    print(a + b)
else:
    print((a + b) % 24)
