from collections import Counter
from itertools import combinations, permutations


def factor(n):
    res = []
    for i in range(2, 1 + int(n ** 0.5)):
        while n % i == 0:
            res.append(i)
            n //= i
    return [n] + res if 1 < n else res


N = int(input())
if N < 10:
    print((0))
    return

cnt = Counter()
for i in range(2, N + 1):
    primes = factor(i)
    cnt += Counter(primes)

ans = 0
for x, y in combinations(cnt, 2):
    if cnt[x] < 4 or 4 > cnt[y]:
        continue
    for z in cnt:
        if z == x or z == y or 2 > cnt[z]:
            continue
        ans += 1

for x, y in permutations(cnt, 2):
    if cnt[x] >= 14 and 4 <= cnt[y]:
        ans += 1

for x, y in permutations(cnt, 2):
    if cnt[x] >= 24 and 2 <= cnt[y]:
        ans += 1

for x in cnt:
    if 74 <= cnt[x]:
        ans += 1

print(ans)
