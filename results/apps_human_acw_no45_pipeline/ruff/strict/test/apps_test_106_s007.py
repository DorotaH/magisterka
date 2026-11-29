n, m, k = map(int, input().split())
a, b = map(int, input().split())
a -= 1
b -= 1
an = a // (k * m)
am = (a % (k * m)) // k
bn = b // (k * m)
bm = (b % (k * m)) // k
res = 0
n -= 1
if an != bn:
    res = res + min(bm + 10, 5 * bm) + min(am + 10, 5 * am)
    if an < bn:
        res = res + (min(bn - an, n - bn + an + 1)) * 15
    else:
        res = res + (min((an - bn), bn + n - an + 1)) * 15
else:
    x = abs(bm - am)
    res = res + min(10 + x, 5 * x)
print(res)
