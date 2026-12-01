from collections import Counter
from itertools import permutations

n = int(input())


def factorization(n):
    p = 2
    fcr = []
    while p**2 <= n:
        while n % p == 0:
            fcr.append(p)
            n //= p
        p += 1
    if 1 < n:
        fcr.append(n)
    return fcr


fcr_l = []
for i in range(1, 1 + n):
    fcr = factorization(i)
    fcr_l += fcr


c = Counter(fcr_l)
fcr_st = set(fcr_l)

ans = []
for p, q, r in permutations(fcr_st, 3):
    if 74 <= c[p]:
        ans.append(p**74)
    if 24 <= c[p] and 2 <= c[q]:
        ans.append((p**24) * (q**2))
    if 14 <= c[p] and c[q] >= 4:
        ans.append((p**14) * (q**4))
    if c[p] >= 4 and c[q] >= 4 and 2 <= c[r]:
        ans.append((p**4) * (q**4) * (r**2))

print(len(set(ans)))
