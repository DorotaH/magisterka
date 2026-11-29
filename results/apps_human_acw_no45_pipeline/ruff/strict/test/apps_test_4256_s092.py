a, b, c = list(map(int, input().split()))
x = b // a
if c <= x:
    print(c)
else:
    print(x)
