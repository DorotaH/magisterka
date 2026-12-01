w, a, b = map(int, input().split())
if not b >= a + w:
    if b + w >= a:
        print("0")
    else:
        print(a - b - w)
else:
    print(b - a - w)
