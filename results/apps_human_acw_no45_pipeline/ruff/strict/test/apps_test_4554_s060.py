w, a, b = map(int, input().split())

if (a <= b <= a + w) or (a <= w + b <= a + w):
    print(0)
elif a + w < b:
    print(b - a - w)
elif w + b < a:
    print(a - b - w)
