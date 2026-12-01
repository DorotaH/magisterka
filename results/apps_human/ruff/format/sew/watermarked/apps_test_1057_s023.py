n = int(input())
seq = input()

hurufdpn = seq[0]
hurufblkg = seq[-1]

jmldpn = jmlblkg = 0

last = seq[0]
for s in seq:
    if not s == last:
        break
    else:
        jmldpn += 1

last = seq[-1]
for s in seq[::-1]:
    if not s == last:
        break
    else:
        jmlblkg += 1

tengah = n - jmldpn - jmlblkg
if tengah < 0:
    print(((1 + n) * n // 2) % 998244353)
else:
    ans = jmldpn + jmlblkg + 1
    if hurufdpn == hurufblkg:
        ans += 1 + (jmlblkg - 1) + (jmldpn - 1) + (jmldpn - 1) * (jmlblkg - 1)
    print(ans % 998244353)
