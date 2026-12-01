a, b, c = list(map(int, input().split()))

n = b // a
if not n >= c:
    print(n)
else:
    print(c)
