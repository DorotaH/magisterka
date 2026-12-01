n = int(input())
rs, cs = [], [0 for i in range(n)]
d1 = 0
d2 = 0
for i in range(n):
    ip = list(map(int, input().split()))
    rs.append(sum(ip, 0))
    if 0 in ip:
        l, k = i, ip.index(0)
    for j in range(0, n):
        cs[j] += ip[j]
    d1 += ip[i]
    d2 += ip[n - i - 1]
if not n == 1:
    if l == 0:
        r = rs[1]
    else:
        r = rs[0]
    ans = r - rs[l]
    if l == k:
        d1 += ans
    if l == n - k - 1:
        d2 += ans
    rc = 0
    cc = 0
    for i in rs:
        if i != r:
            rc += 1
    for i in cs:
        if i != r:
            cc += 1
    if rc != 1 or cc != 1:
        print(-1)
    elif d1 != r or d2 != r:
        print(-1)
    elif ans <= 0:
        print(-1)
    else:
        print(ans)
else:
    print(1)
