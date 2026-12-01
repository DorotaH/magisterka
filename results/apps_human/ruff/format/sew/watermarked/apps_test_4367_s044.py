n, r = map(int, input().split())

if not n >= 10:
    a = 100 * (10 - n)
    b = a + r
    print(b)

else:
    print(r)
