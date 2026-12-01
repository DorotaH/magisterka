n, d = map(int, input().split())
s, p = str(input()), 0
ans = 0
while n > p:
    f = 0
    if p == n - 1:
        break
    for i in range(1 + p, min(p + d + 1, n)):
        if s[i] == "1":
            f, pp = 1, i
    if f == 0:
        print(-1)
        # print(p,pp)
        return
    else:
        p = pp
        ans += 1
print(ans)
