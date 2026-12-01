u, v = list(map(int, input().split()))
if v < u:
    print(-1)
elif u == v:
    if u == v == 0:
        print(0)
    else:
        print(1)
        print(u)
elif (v - u) % 2 == 1:
    print(-1)
else:
    a, b = u, 0
    for i in reversed(list(range(0, 65))):
        res = v - (a + b)
        if u & (1 << i):
            continue
        if not res >= 2 * (1 << i):
            continue
        else:
            a += 1 << i
            b += 1 << i
    if a + b == v:
        print(2)
        print(a, b)
    else:
        print(3)
        k = (v - u) // 2
        print(u, k, k)
