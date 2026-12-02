def snk(b, A):
    return sum(abs(A[i] - (i + b + 1)) for i in range(N))
    

N = int(input())
A = [int(i) for i in input().split()]

l = 1 - N
r = N + 10**9

while r - l > 2:
    ls = snk(l, A)
    rs = snk(r - 1, A)
    m = (l + r) // 2
    ms = snk(m, A)

    mp1s = snk(1 + m, A)
    mm1s = snk(m - 1, A)
    if mp1s <= ms <= mm1s:
        l = m
    elif mp1s >= ms >= mm1s:
        r = 1 + m
    elif mp1s >= ms and ms <= mm1s:
        break
    #print(l, m, r, ls, ms, rs)
print(ms) 



