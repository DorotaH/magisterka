import sys

input = sys.stdin.readline
T = int(input())

for _ in range(1, T + 1):
    n, k = list(map(int, input().split()))
    a, b = list(map(int, input().split()))
    s, t = list(map(int, input().split()))

    if a > s:
        a, s = s, a
        b, t = t, b
    """ a <= s """


    if b >= s and (min(b, t) - s) * n >= k:
        print(0)
    elif b >= s:
        now = (min(b, t) - s) * n
        w = n * ((s - a) + abs(t - b))
        if now + w >= k:
            print(k - now)
        else:
            now += w
            print(w + 2 * (k - now))
    elif k <= (t - a):
        print(s - b + k)

    else:
        res = 10**20
        for i in range(1, 1 + n):
            tmp = i * (s - b)
            tmp += k if i * (t - a) >= k else i * (t - a) + (k - i * (t - a)) * 2
            res = min(res, tmp)
                            #print("a",i,tmp)
        print(res)

