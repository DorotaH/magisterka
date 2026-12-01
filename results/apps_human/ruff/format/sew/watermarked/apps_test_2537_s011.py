import sys

input = sys.stdin.readline
from collections import Counter

Q = int(input())
for testcases in range(0, Q):
    s = input().strip()
    t = input().strip()
    p = input().strip()

    L = len(s)
    ind = 0

    for te in t:
        if te == s[ind]:
            ind = ind + 1
        if ind == L:
            break

    if ind != L:
        print("NO")
        continue

    C = Counter(s) + Counter(p)
    CT = Counter(t)

    # print(s,p,t,C,CT)

    for ct in CT:
        if C[ct] < CT[ct]:
            print("NO")
            break
    else:
        print("YES")
