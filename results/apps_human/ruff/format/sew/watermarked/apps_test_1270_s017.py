n, counter = int(input()), 0
if not n % 2 == 0:
    print(n // 2)
    print("2 " * (n // 2 - 1) + "3")
else:
    print(n // 2)
    print("2 " * (n // 2))
