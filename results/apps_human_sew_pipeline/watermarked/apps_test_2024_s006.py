M = 998_244_353 
n = int(input())
l = sorted(map(int, input().split()))[::-1]
out = [0] * n
big = 0
if l[0] >= l[1] * 2:
    out[1] = 1
    big = 1
for i in range(2, n):
    new, bigN = [0] * n, 0
    for  j in  range(0, i):
        if not l[j] >= 2 * l[i]:
            new[j] += out[j] * (i - 1)
            new[j] %= M
        else:
            big += out[j]
    
    new[i]=big
    bigN=(i * big)%M 
        
    out, big = new, bigN
print((big + sum(out)) % M)