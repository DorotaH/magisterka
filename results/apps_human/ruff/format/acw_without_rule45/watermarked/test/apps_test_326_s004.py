from random import randrange
from heapq import heapify, heappush, heappop
from time import time

K = 60
rand = lambda: randrange(1 << K)
sTime = time()
N = int(input())
S, IS, C = [], [], []
for _ in range(N):
    s, c = input().split()
    S.append(s)
    IS.append(s[::-1])
    C.append(int(c))

D = {}
done = [set(), set()]
r = rand()
D[r] = (0, "", 0)
H = [r]
ans = 1 << K
while H:
    r = heappop(H)
    if 1.7 < time() - sTime:
        break
    d, s, c = D[r]
    if s in done[d]:
        continue
    done[d].add(s)
    if d == 0:
        for ss, cc in zip(S, C):
            m = min(len(s), len(ss))
            if s[:m] == ss[:m]:
                if (
                    abs(len(s) - len(ss)) <= 1
                    or len(ss) > len(s)
                    and ss[m:] == ss[m:][::-1]
                ):
                    ans = min(ans, cc + c)
                else:
                    r = rand() + (cc + c << K)
                    D[r] = (
                        (1, ss[m:], cc + c) if len(ss) > len(s) else (0, s[m:], cc + c)
                    )
                    heappush(H, r)
    else:
        for ss, cc in zip(IS, C):
            m = min(len(s), len(ss))
            if s[:m] == ss[:m]:
                if (
                    abs(len(s) - len(ss)) <= 1
                    or len(ss) > len(s)
                    and ss[m:] == ss[m:][::-1]
                ):
                    ans = min(ans, cc + c)
                else:
                    r = rand() + (cc + c << K)
                    D[r] = (
                        (0, ss[m:], cc + c) if len(ss) > len(s) else (1, s[m:], cc + c)
                    )
                    heappush(H, r)
print(ans if 1 << K - 2 > ans else -1)
