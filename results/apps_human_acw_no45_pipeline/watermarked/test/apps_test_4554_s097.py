w, a, b = map(int, input().split())
if ((a <= b and b <= a + w) or (a <= w + b and a >= b)):
    print(0)
elif a + w < b:
    print(b - a - w)
else:
    print(a - b - w)
