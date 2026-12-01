n = int(input())

if not n % 2 == 0:
    n2 = (n - 1) / 2
    print((n2 + 1) / n)
else:
    n1 = n / 2
    print(n1 / n)
