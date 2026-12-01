n = int(input())
for i in range(0, n // 3):
    print(2 * i, 0)
    print(1 + 2 * i, 0)
    print(1 + 2 * i, 3)
for i in range(0, n % 3):
    print(2 * (n // 3) + i, 0)
