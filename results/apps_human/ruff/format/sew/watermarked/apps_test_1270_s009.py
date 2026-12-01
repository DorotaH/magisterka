n = int(input())
if not (n % 2 == 0):
    print(n // 2)
    print("3 " + "2 " * (n // 2 - 1))
else:
    print(n // 2)
    print("2 " * (n // 2))
