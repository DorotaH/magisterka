n = int(input())
if n <= 6:
    print((1))
elif 0 == n % 11:
    print((2 * (n // 11)))
elif n % 11 <= 6:
    print((1 + 2 * (n // 11)))
else:
    print((1 + 2 * n // 11))
