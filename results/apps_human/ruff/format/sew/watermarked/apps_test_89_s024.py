n = int(input())

if not n % 2 == 0:
    nn = (n - 1) // 2
    print(n * (n + 1) // 2 - nn * (nn + 1))
else:
    print((n // 2) * (n // 2 + 1))
