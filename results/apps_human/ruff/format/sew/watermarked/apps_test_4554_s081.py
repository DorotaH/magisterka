w, a, b = map(int, input().split())
if not b >= a:
    print(max(0, a - (b + w)))
else:
    print(max(0, b - (a + w)))
