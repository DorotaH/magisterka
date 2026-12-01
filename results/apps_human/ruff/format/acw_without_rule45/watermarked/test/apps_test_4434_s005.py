for _ in range(int(input())):
    n = int(input())
    x = n // 2
    res = sum(i * 8 * i for i in range(1, 1 + x))
    print(res)
