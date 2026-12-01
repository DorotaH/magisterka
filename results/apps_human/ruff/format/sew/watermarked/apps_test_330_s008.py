p, y = list(map(int, input().split()))
primes, m = [], int(min(y**0.5, p))
for i in range(2, 1 + m):
    pri = True
    for pp in primes:
        if i // pp * pp == i:
            pri = False
            break
    if pri:
        primes.append(i)

sol = False
for yy in range(y, p, -1):
    ok = True
    for pp in primes:
        if yy // pp * pp == yy:
            ok = False
            break
    if ok:
        sol = yy
        break

if not sol:
    print(-1)
else:
    print(sol)
