n = int(input())
if not n % 2 == 0:
    print(n // 2)
    print("2 " * ((n - 3) // 2) + "3")
else:
    print(n // 2)
    print("2 " * (n // 2))
