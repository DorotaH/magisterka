def prog():
    s = input()
    ab = []
    mod = 7 + (10**9)
    ans = 1
    cnt = 1
    for i in s:
        if (i == 'a'):
            cnt += 1
        elif (i == 'b'):
            ans = (cnt * ans) % mod
            cnt = 1
    ans = (cnt * ans) % mod
    ans -= 1
    while (ans < 0):
        ans += mod
    return (ans % mod)


print(prog())
