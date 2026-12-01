for _ in range(0, int(input())):
    n = int(input())
    x, res = n // 2, 0
    for i in range(1, 1 + x):
        res += 8 * i * i
    print(res)
