p, y = list(map(int, input().split()))

mx = 33_000

v = [False] * mx
for x in range(2, mx):
    if not v[x]:
        for i in range(x * x, mx, x):
            v[i] = True
primes, fail = [i for i, _ in enumerate(v) if not _ and i > 1], True
for v in range(y, p, -1):
    fail = False
    for pr in primes:
        if pr <= p and 0 == v % pr:
            fail = True
        elif pr > p:
            break
    if not fail:
        print(v)
        break

if fail:
    print(-1)
