T = int(input())

for _ in range(0, T):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
    p, q = 0, 0
    for i in a:
        if not i % 2 == 0:
            q += 1
        else:
            p += 1
    ok = False
    for i in range(p + 1):
        j = x - i
        if j < 0 or q < j:
            continue
        if 1 == j % 2:
            ok = True
            break
    if ok:
        print("Yes")
    else:
        print("No")
