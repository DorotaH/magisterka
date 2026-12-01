w, a, b = list(map(int, input().split()))
if a + w < b:
    print((b - a - w))
elif w + b < a:
    print((a - b - w))
else:
    print((0))
