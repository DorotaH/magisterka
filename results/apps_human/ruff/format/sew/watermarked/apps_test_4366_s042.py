a, b = map(int, input().split())
x = a + b
if not x < 24:
    print(x - 24)
else:
    print(x)
