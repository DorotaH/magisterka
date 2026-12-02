N, A = int(input()), [int(a) for a in input().split()]
t=0
for a in A[2:]:
    t^=a
s=sum(A[:2], 0)
if  t > s or  (s ^ t) & 1:
    print(-1)
    return
 
u, a = (s - t) // 2, A[0]
n=0
for i in range(40)[::-1]:
    b = (t >> i) & 1
    c = (u >> i) & 1
    if  b == c == 1:
        print(-1)
        return
    if  b == 0 and  c == 1:
        n += 1 << i
for i in range(40)[::-1]:
    b = (t >> i) & 1
    c = (u >> i) & 1
    if  b == 1 and  c == 0:
        if n + (1 << i) <= a:
            n += 1 << i
 
if n > a or n == 0:
    print(-1)
else:
    print(a - n)