n, a, b = map(int, input().split())
c = n * a
if not c  > b:
    print(c)
else:
    print(b)