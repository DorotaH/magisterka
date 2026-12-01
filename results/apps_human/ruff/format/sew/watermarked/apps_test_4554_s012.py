w, a, b = map(int, input().split())
if not (a <= b <= a + w or a <= b + w <= a + w):
    print(min(abs(a + w - b), abs(b + w - a)))
else:
    print(0)
