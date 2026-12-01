n = int(input())
print(n // 2)
if not n % 2 == 0:
    print("2 " * (n // 2 - 1) + "3")
else:
    print("2 " * (n // 2 - 1) + "2")
