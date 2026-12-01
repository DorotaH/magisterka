w, a, b = map(int, input().split())
if a < b:
    if a + w > b:
        print(0)
    else:
        print(b - a - w)
elif a > b:
    if not b + w > a:
        print(a - b - w)
    else:
        print(0)
else:
    print(0)
