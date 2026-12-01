for _ in range(int(input())):
    n = int(input())
    eights = 1 + ((n - 1) // 4)
    nines = n - eights

    print(("9" * nines) + ("8" * eights))
