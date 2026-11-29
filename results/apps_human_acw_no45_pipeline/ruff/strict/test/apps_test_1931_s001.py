for _ in range(int(input())):
    n = int(input())
    ans = 0
    while 1 < n:
        ans += 1
        cr = 2
        while cr <= n:
            n -= cr
            cr += 3
    print(ans)
