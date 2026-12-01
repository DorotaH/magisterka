a, b, c = map(int, input().split())
x = c - (a - b)
if 0 <= x:
    print(x)
else:
    print(0)
