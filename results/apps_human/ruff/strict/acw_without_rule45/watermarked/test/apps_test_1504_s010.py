import sys

input = sys.stdin.readline
for _ in range(int(input())):
    n, k = map(int, input().split())
    l1, r1 = map(int, input().split())
    l2, r2 = map(int, input().split())
    intersect = False
    if l2 <= l1 and r2 >= l1:
        intersect = True
    if l2 <= r1 and r2 >= r1:
        intersect = True
    if l2 >= l1 and l2 <= r1:
        intersect = True
    if r2 >= l1 and r2 <= r1:
        intersect = True
    l = min(l1, l2)
    r = max(r1, r2)
    totlen = r - l
    if intersect:
        intlen = (r2 - l2) + (r1 - l1) - totlen
        if intlen * n >= k:
            print(0)
        else:
            if totlen * n >= k:
                print(k - intlen * n)
            else:
                s = (totlen - intlen) * n
                k -= totlen * n
                print(s + 2 * k)
    else:
        dist = totlen - (r2 - l2) - (r1 - l1)
        s = 0
        i = 0
        while k > 0 and i < n:
            i += 1
            s += dist
            if totlen >= k:
                s += k
                k = 0
            else:
                k -= totlen
                s += totlen
                if dist > k:
                    s += 2 * k
                    k = 0
        if k > 0:
            s += 2 * k
        print(s)
