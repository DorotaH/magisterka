read = lambda: list(map(int, input().split()))
n, m, k = read()
a, b = read()
pa = (a - 1) // (k * m) + 1
fa = ((a - 1) % (k * m)) // k + 1
pb = (b - 1) // (k * m) + 1
fb = ((b - 1) % (k * m)) // k + 1
Tp = min(abs(pa - pb), abs(pa - pb + n), abs(pb - pa + n)) * 15
if pa == pb:
    Tf = min(5 * abs(fa - fb), abs(fa - fb) + 10)
else:
    cnt1 = min(5 * (fa - 1), (fa - 1) + 10)
    cnt2 = min(5 * (fb - 1), (fb - 1) + 10)
    Tf = cnt1 + cnt2
ans = Tf + Tp
print(ans)
