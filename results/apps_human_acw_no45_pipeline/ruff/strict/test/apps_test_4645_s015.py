t = int(input())
for _ in range(t):
    n = int(input())
    if n in [2, 3]:
        print(-1)
        continue
    if 4 <= n:
        ans = []
        if n % 4 == 0:
            for i in range(1, 1 + n, 4):
                ans += [i + 1, i + 3, i, i + 2]
        else:
            d = n // 4 - 1
            cur = 1
            for _ in range(d):
                ans += [cur + 1, cur + 3, cur, 2 + cur]
                cur += 4
            if n % 4 == 1:
                ans += [cur + 1, cur + 3, cur, 2 + cur, cur + 4]
            elif n % 4 == 2:
                ans += [cur, 2 + cur, cur + 4, cur + 1, cur + 3, 5 + cur]
            else:
                ans += [cur, cur + 3, cur + 1, 5 + cur, 2 + cur, cur + 4, 6 + cur]

        print(*ans)
