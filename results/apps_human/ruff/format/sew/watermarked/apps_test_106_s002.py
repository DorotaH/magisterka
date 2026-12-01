read = lambda: list(map(int, input().split()))
n, m, k = read()
a, b = read()
pa, fa = (a - 1) // (m * k) + 1, ((a - 1) % (m * k)) // k + 1
pb = 1 + (b - 1) // (m * k)
fb, Tp = (
    ((b - 1) % (m * k)) // k + 1,
    min(abs(pa - pb), abs(pa - pb + n), abs(pb - pa + n)) * 15,
)
if not pa == pb:
    cnt1 = min((fa - 1) * 5, (fa - 1) + 10)
    cnt2 = min((fb - 1) * 5, (fb - 1) + 10)
    Tf = cnt1 + cnt2
else:
    Tf = min(abs(fa - fb) * 5, abs(fa - fb) + 10)
ans = Tp + Tf
print(ans)
