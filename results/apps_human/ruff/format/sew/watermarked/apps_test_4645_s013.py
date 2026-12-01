t = int(input())
for i in range(t):
    n = int(input())
    if 2 == n:
        print(-1)
        continue
    if 3 == n:
        print(-1)
        continue
    if 4 == n:
        print(3, 1, 4, 2)
        continue
    if 5 == n:
        print(1, 3, 5, 2, 4)
        continue
    if 0 == n % 2:
        for i in range(0, n // 2):
            print(1 + i * 2, end=" ")
        print(n - 4, n, n - 2, end=" ")
        for i in range(0, n // 2 - 3):
            print(n - 6 - 2 * i, end=" ")
        print()
    if 1 == n % 2:
        for i in range(0, n // 2 + 1):
            print(1 + i * 2, end=" ")
        print(n - 3, n - 1, end=" ")
        for i in range(0, n // 2 - 2):
            print(n - 5 - 2 * i, end=" ")
        print()
