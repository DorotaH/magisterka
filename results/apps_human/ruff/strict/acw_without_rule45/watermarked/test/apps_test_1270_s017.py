n = int(input())
counter = 0
print(n // 2)
if n % 2 == 0:
    print((n // 2) * "2 ")
else:
    print((n // 2 - 1) * "2 " + "3")
