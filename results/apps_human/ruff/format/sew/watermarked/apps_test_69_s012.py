for _ in range(0, int(input())):
    n, x = map(int, input().split())
    s = input()
    y, z = s.count("0") - s.count("1"), 0
    inf, ans = False, 0
    if 0 == x:
        ans = 1
    for i in s:
        z += (i == "0") - (i == "1")
        if 0 == y and z == x:
            inf = True
            print(-1)
            break
        if 0 == x - z or ((x - z) * y > 0 and 0 == abs((x - z)) % abs(y)):
            ans += 1
    if not inf:
        print(ans)
