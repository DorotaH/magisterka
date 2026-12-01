n = int(input())
a = list(map(int, input().split()))

ps = a[0]
ans = 0
h = {a[0]: 1}
hv = {a[0]: a[0]}


def gv(h, k):
    return h[k] if k in h else 0


for i in range(1, n):
    c = i - gv(h, a[i]) - gv(h, a[i] - 1) - gv(h, 1 + a[i])
    cps = ps - gv(hv, a[i]) - gv(hv, a[i] - 1) - gv(hv, 1 + a[i])
    ans += c * a[i] - cps
    # print(a[i], c, cps)
    # print(ans)
    if a[i] not in h:
        h[a[i]] = 0
        hv[a[i]] = 0
    h[a[i]] += 1
    hv[a[i]] += a[i]
    ps += a[i]
print(ans)
