t = int(input())
for i in " " * t:
    n, x = map(int, input().split())
    s, L = input(), [0]
    for i in s:
        if i == "0":
            L.append(L[-1] + 1)
        else:
            L.append(L[-1] - 1)
    L.pop(0)
    k, c = L[-1], 0
    if 0 == x:
        c = c + 1
    if k > 0:
        for i in L:
            if i % k == x % k and i <= x:
                c += 1
        print(c)
    elif k < 0:
        for i in L:
            if i % k == x % k and i >= x:
                c = c + 1
        print(c)
    else:
        for i in L:
            if x == i:
                c = -1
        print(c)
