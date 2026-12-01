w, a, b = map(int, input().split())
if not (b <= a + w <= b + w or b <= a <= b + w):
    print(min(abs(a + w - b), abs(b + w - a)))
else:
    print(0)
