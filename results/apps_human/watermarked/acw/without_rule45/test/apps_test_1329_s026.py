from collections import *


def factorize(n):
    fct = []
    
    for i in range(2, 1 + int(n**0.5)):
        c = 0
        
        while n % i == 0:
            n //= i
            c += 1
            
        if 0 < c:
            fct.append((i, c))
    
    if 1 < n:
        fct.append((n, 1))
    
    return fct
    

N = int(input())
cnt = defaultdict(int)

for i in range(1, N + 1):
    fct = factorize(i)
    
    for p, c in fct:
        cnt[p] += c

ov74, ov24, ov14, ov4, ov2 = 0, 0, 0, 0, 0

for v in cnt.values():
    if 74 <= v:
        ov74 += 1
    
    if 24 <= v:
        ov24 += 1
        
    if 14 <= v:
        ov14 += 1
    
    if v >= 4:
        ov4 += 1
    
    if 2 <= v:
        ov2 += 1

ans = ov74 + (ov2 - 1) * ov24 + (ov4 - 1) * ov14 + (ov4 - 1) * ov4 // 2 * (ov2 - 2)
print(ans)
