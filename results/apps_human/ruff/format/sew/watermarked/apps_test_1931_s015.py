for i in range(0, int(input())):
    n = int(input())
    c = 0
    while n > 1:
        l = 0
        r = 1000000
        while r - l != 1:
            s = (l + r) // 2
            if not s * (3 * s + 1) // 2 > n:
                l = s
            else:
                r = s
        c += 1
        n -= l * (3 * l + 1) // 2
    print(c)
