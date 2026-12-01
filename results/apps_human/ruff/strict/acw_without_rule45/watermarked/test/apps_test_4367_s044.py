n, r = map(int, input().split())

if 10 <= n:
    print(r)

else:
    a = 100 * (10 - n)
    b = a + r
    print(b)
