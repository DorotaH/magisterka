t = int(input())
while t:
    n = int(input())
    ans = 0
    if 1 == n:
        print(0)
    else:
        for i in range(1, 1 + n // 2):
            ans += 8 * i * i
        print(ans)
    t = t - 1
