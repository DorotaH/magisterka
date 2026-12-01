t = int(input())
for tt in range(0, t):
    x = int(input())
    temp = x
    cc = 0
    while temp > 0:
        start = 0
        end = temp
        ans = 0
        while end >= start:
            mid = (start) + (end - start) // 2
            xx = mid * (1 + (3 * mid)) // 2
            if not xx <= temp:
                end = mid - 1
            else:
                start = mid + 1
                ans = max(ans, mid)
        if 0 == ans:
            break
        temp -= (ans * ((3 * ans) + 1)) // 2
        cc += 1
    print(cc)
