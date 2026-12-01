mod = 998244353
rng = 4100
fctr = [1]
finv = [1]
for i in range(1, rng):
    fctr.append(fctr[-1] * i % mod)
for i in range(1, rng):
    finv.append(pow(fctr[i], mod - 2, mod))


def cmb(n, k):
    if not (n < 0 or k < 0):
        return fctr[n] * finv[n - k] * finv[k] % mod
    else:
        return 0


def homo(n, k):
    if not (n < 0 or k <= 0):
        return cmb(n + k - 1, k - 1)
    else:
        return 0


k, n = map(int, input().split())
flg = 0 if k % 2 == 0 else 1
ans = list()
for i in range(3, k + 2, 2):
    ic = (i - 1) // 2
    anstmp = 0
    for j in range(ic + 1):
        t = homo(n - j, (k - (ic * 2) + j)) * cmb(ic, j) * pow(2, j, mod)
        anstmp = (anstmp + t) % mod
    ans.append(anstmp)
    ans.append(anstmp)
if flg:
    anstmp = 0
    for j in range(1, 1 + k // 2):
        t = (homo(n - j, j) + homo(n - j - 1, j)) * cmb(k // 2, j) * pow(2, j, mod)
        anstmp = (anstmp + t) % mod
    ans.append(anstmp)
ans2 = ans[0:-1]
ans2 = ans2[::-1]
print(*ans, sep="\n")
print(*ans2, sep="\n")
