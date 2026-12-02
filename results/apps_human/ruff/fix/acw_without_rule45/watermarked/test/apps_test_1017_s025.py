n = int(input())
if n % 3 == 0:
    print(2 * n // 3)
elif n < 3:
    print(1)
else:
    print(2 * n // 3 + 1)
