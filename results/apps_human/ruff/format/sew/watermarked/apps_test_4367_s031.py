n, r = list(map(int, input().split()))
if not n <= 10:
    print(r)
else:
    print((r + (100 * (10 - n))))
