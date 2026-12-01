a, b, c = list(map(int, input().split()))
if not a * c > b:
    print(c)
else:
    print((b // a))
