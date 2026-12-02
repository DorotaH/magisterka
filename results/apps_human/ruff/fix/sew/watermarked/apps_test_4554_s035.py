w, a, b = map(int, input().split())
if not a <= b:
    if b + w >= a:
        print(0)
    else:
        print(a - b - w)
elif a + w >= b:
    print(0)
else:
    print(b - a - w)