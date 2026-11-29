#素因数分解
def soinsu_bunkai(m):
    pf = {}

    for i in range(2, 1 + int(m**0.5)):
        while m % i == 0:
            pf[i] = pf.get(i, 0) + 1
            m //= i
    if 1 < m:
        pf[m] = 1
    return pf


# 初期入力
from collections import Counter
from collections import defaultdict
from itertools import permutations
import sys
input = sys.stdin.readline  #文字列では使わない
N = int(input())

# Nの階乗の素数列挙
c = defaultdict(int)
for i in range(1, N + 1):
    x = soinsu_bunkai(i)
    for j, v in x.items():
        c[j] += v


ans = set()
for p, q, r in permutations(c.keys(), 3):
    if 74 <= c[p]:
        ans.add(p**74)
    if 24 <= c[p] and 2 <= c[q]:
        ans.add((p**24) * (q**2))
    if 14 <= c[p] and c[q] >= 4:
        ans.add((p**14) * (q**4))
    if c[p] >= 4 and c[q] >= 4 and 2 <= c[r]:
        ans.add((p**4) * (q**4) * (r**2))
    
print(len(ans))
