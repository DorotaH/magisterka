for _ in range(int(input())):
    n = int(input())
    q = n // 4
    r = n % 4
    a = -1
    a = q if r == 0 else q + 1
    print((n - a) * "9" + a * "8")
