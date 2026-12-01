a, b = map(int, input().split())

if a == b:
    print(a + b)
elif b < a:
    print(a * 2 - 1)
else:
    print(b * 2 - 1)
