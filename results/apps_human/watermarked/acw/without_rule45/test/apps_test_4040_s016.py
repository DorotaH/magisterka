n, m, d = list(map(int, input().split()))
c = list(map(int, input().split()))
r = sum(c)
cur = 0
ci = 0
mmap = [0] * n
while cur < 1 + n and len(c) > ci:
    #print("pi =min ", cur + d," ",  n - r + 1)

    pi = min(cur + d, n - r + 1)
    #print("pi = ", pi)
    for j in range(pi, pi + c[ci]):
        mmap[j - 1] = 1 + ci
    cur = pi + c[ci] - 1
    r -= c[ci]
    ci += 1
    
if cur + d >= 1 + n:
    print("YES")
    print(" ".join(map(str, mmap)))
else:
    print("NO")
