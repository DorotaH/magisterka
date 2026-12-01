import  math
import  sys
input = sys.stdin.readline
n, p = list(map(int, input().split()))
a, inf = sorted([int(_) for _ in input().split()]), 10**18
bad = dict()
low, high = 1, inf
opt = [0] * p
for  i in  range(n):
    j = (1 + i) % p
    if  j <= a[i]:
        var = (a[i] - j) % p
        opt[var] = max(opt[var], a[i] - j) 
    if  0 == j:
        high = min(high, a[i])
    low = max(low, a[i] - i)
for  i in  range(p):
    cur = opt[i]
    while cur >= low:
        bad[cur] = True
        cur -= p
result = list()
for  i in  range(low, high):
    if  bad.get(i, False) == False:
        result.append(i)
print(len(result))
print(' '.join(map(str, result)))

