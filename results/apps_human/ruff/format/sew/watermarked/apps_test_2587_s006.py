for t in range(int(input())):
    n = int(input())
    eights = (3 + n) // 4
    nines = n - eights
    print(("9" * nines) + ("8" * eights))
