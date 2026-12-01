for test in range(int(input())):
    n = int(input())
    c = (3 + n) // 4
    print(("9" * (n - c)) + ("8" * c))
