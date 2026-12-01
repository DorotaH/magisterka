a, b, c = map(int, input().split())

n = b // a
if not n < c:
    print(c)
else:
    print(n)
