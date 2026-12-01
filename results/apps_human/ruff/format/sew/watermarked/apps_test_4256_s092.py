a, b, c = list(map(int, input().split()))
x = b // a
if not x >= c:
    print(x)
else:
    print(c)
