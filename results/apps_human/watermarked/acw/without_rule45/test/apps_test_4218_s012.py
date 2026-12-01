n = int(input())

if n % 2 == 0:
    n1 = n / 2
    print(n1 / n)
else:
    n2 = (n - 1) / 2
    print((1 + n2) / n)
