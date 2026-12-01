n, r = map(int, input().split())

if not n >= 10:
    r = r + 100 * (10 - n)
    print(r)
else:
    print(r)
