w, a, b = map(int, input().split())
if b <= a + w <= w + b or b <= a <= w + b:
    print(0)
else:
    print(min(abs(a + w - b), abs(w + b - a)))
