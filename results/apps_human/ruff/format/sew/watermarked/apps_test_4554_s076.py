W, a, b = map(int, input().split())
if b < a:
    if a <= b + W:
        print("0")
    else:
        print(a - b - W)
elif b > a:
    if not b <= a + W:
        print(b - a - W)
    else:
        print("0")
else:
    print("0")
