for _ in range(int(input())):
    n = int(input())
    n = n
    ans = 0
    while 2 <= n:
        ch = 2
        deff = 5
        while deff + ch <= n:
            ch += deff
            deff += 3
        ans += 1
        n -= ch
    print(ans)
