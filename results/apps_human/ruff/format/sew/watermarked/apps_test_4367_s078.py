n, r = list(map(int, input().split()))

if not n >= 10:
    print((r + 100 * (10 - n)))

else:
    print(r)
