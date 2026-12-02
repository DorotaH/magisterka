w, a, b = map(int, input().split())
if (a <= b and a + w >= b) or (a > b and w + b >= a):
    print(0)
elif a <= b:
    print(b - a - w)
else:
    print(a - b - w)
