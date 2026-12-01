for _ in range(int(input())):
    n = int(input())
    x = (3 + n) // 4
    y = n - x
    print(("9" * y) + ("8" * x))
