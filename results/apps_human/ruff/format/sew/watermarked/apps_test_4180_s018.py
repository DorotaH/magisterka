n = int(input())

if not n < 1000:
    if n % 1000 == 0:
        print((0))
    else:
        x = n // 1000
        print((1000 * (x + 1) - n))
else:
    print((1000 - n))
