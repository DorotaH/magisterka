w, a, b = map(int, input().split())
if a <= b <= a + w or a <= w + b <= a + w:
    print(0)
else:
    print(min(abs(a + w - b), abs(w + b - a)))
