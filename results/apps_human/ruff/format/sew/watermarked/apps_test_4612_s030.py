a, b = map(int, input().split())


x = (a + b) / 2
if not x % 1 == 0:
    print(int(x + 1))
else:
    print(int(x))
