w, a, b = map(int, input().split())
# a,a+w b,b+w
if b <= a <= w + b or a <= b <= a + w:
    print(0)
else:
    print(min(abs(b - a - w), abs(w + b - a)))
