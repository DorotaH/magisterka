# cook your dish here
n, m, k = map(int, input().split())
bom = [list(map(int, input().split())) for _ in range(k)]
count = m + n - 2

if k in [3, 4]:
    print('NO')
else:
    can = True
    for b in bom:
        y, x, t, f = b
        if y == 1 and x == 1:
            can = False
    sets = {1} if can else set()
    for i in range(1, count + 1):
        for b in bom:
            y, x, t, f = b
            gap = y + x - i - 1
            s_dura = i - t - 1
            if s_dura > 0:
                gap = abs(gap)
                temp = s_dura - gap
                if temp >= 0 and temp % f == 0:
                    if 1 <= abs(i - x + 1) <= n:
                        sets.discard(x)
                    if 1 <= abs(i - y + 1) <= m:
                        sets.discard(abs(i - y + 1))
            if gap == 0:
                sets.discard(x)

        if not sets:
            break

        # print(sets)
        for v in list(sets):
            if v <= i - n + 1:
                sets.remove(v)
            if 1 + v > i - n + 1:
                sets.add(1 + v)
        sets.discard(1 + m)

    if m in sets:
        print("YES")
        print(count)
    else:
        print("NO")

