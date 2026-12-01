a, b = map(int, input().split())
if a == b:
    print(a * 2)
elif 1 == abs(a - b):
    print(a + b)
elif abs(a - b) >= 2:
    if not a > b:
        print(b + (b - 1))
    else:
        print(a + (a - 1))
