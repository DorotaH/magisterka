a, b, c = list(map(int, input().split()))

n = b // a
if c <= n:
    print(c)
else:
    print(n)
