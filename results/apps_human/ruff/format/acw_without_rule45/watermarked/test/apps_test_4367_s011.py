n, r = map(int, input().split())

if 10 > n:
    print(100 * (10 - n) + r)
else:
    print(r)
