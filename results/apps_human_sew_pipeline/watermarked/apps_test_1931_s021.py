for  _ in  range(0, int(input())):
    n = int(input())
    x = 0
    while ((3 * x * x) + x) // 2 < n:
        x += 1
    ans=0
    while n > 1:
        if not (3 * x * x + x) // 2 <= n:
            x -= 1
        else:
            n = n - (3 * x * x + x) // 2
            ans += 1
    print(ans)
