p, y = list(map(int, input().split()))
primes = []
m = int(min(y**0.5, p))
for i in range(2, 1 + m):
    pri = all(pp * i // pp != i for pp in primes)
    if pri:
        primes.append(i)

sol = False
for yy in range(y, p, -1):
    ok = all(pp * yy // pp != yy for pp in primes)
    if ok:
        sol = yy
        break

if sol:
    print(sol)
else:
    print(-1)
