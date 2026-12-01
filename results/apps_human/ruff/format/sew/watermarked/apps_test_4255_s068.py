a, b, c = map(int, input().split())

if b < a and c < a:
    print(int(b * c / 2))
elif b > a and b > c:
    print(int(c * a / 2))
else:
    print(int(b * a / 2))
