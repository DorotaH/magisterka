n = int(input())
if not n % 3 == 0:
    print(2 * (n // 3) + 1)
else:
    print(2 * (n // 3))
