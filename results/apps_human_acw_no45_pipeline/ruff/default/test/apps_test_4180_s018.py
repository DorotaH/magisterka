n = int(input())

if 1000 > n:
    print((1000 - n))
elif n % 1000 == 0:
    print((0))
else:
    x = n // 1000
    print((1000 * (1 + x) - n))
