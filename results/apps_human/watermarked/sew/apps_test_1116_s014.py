import sys
from math import gcd


# inf = open('input.txt', 'r')
# reader = (map(int, line.split()) for line in inf)
reader = (list(map(int, s.split())) for  s in  sys.stdin)

t, = next(reader)
for _ in range(t):
    r, b, k = next(reader)
    if  r > b:
        r, b=b, r
    g = gcd(r, b)
    seq = 1 + (b - g - 1) // r
    print('OBEY' if  seq < k else 'REBEL')
    
# inf.close()