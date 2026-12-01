a, b, c = map(int, input().split())

d = b // a

if not d > c:
    print(d)
else:
    print(c)
