for _ in range(int(input())):
    n = int(input())
    q, r = n // 4, n % 4
    a = -1
    a = q if r == 0 else q + 1
    print(("9" * (n - a)) + ("8" * a))
