
N = int(input())
A = [int(i) for i in input().split()]


def snk(b):
    return sum(abs(A[i] - (i + b + 1)) for i in range(N))
    

l = 1 - N
r = N + 10**9

while 2 < r - l:
    m = (l + r) // 2
    ms = snk(m)
    mp1s = snk(1 + m)
    mm1s = snk(m - 1)
    if mp1s <= ms <= mm1s:
        l = m
    elif mp1s >= ms >= mm1s:
        r = 1 + m
    elif mp1s >= ms and ms <= mm1s:
        break
    #print(l, m, r, ls, ms, rs)
print(ms)
