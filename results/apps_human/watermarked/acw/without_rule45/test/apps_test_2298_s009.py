from math import gcd

t = int(input())
for __ in range(t):
    a, b, q = list(map(int, input().split()))
    if a > b:
        a, b = b, a
    g = a * b // gcd(a, b)

    # 1以上m以下
    def solve(m):
        if m == 0:
            return 1
        aa, bb = divmod(1 + m, g)
        ret = aa * b
        ret += min(bb, b)
        return ret
    
    def br(l, r):
        return sum(bool((i % a) % b != (i % b) % a)
               for i in range(l, 1 + r))

    res = []
    # brt = []
    for _ in range(q):
        l, r = list(map(int, input().split()))
        if b % a == 0:
            res.append(0)
        else:
            res.append(r - l + 1 - (solve(r) - solve(l - 1)))
        # brt.append(br(l, r))
    print(*res)
    # print(*brt)
