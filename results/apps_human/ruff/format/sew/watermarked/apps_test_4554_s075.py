w, a, b = map(int, input().split())
# a,a+w b,b+w
if not (b <= a <= b + w or a <= b <= a + w):
    print(min(abs(b - a - w), abs(b + w - a)))
else:
    print(0)
