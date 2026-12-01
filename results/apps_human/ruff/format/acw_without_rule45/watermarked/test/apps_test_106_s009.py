from math import *

n, m, k = map(int, input().split())
a, b = map(int, input().split())
a -= 1
b -= 1
poda, podb = a // (k * m), b // (k * m)
levela, levelb = (a % (k * m)) // k, (b % (k * m)) // k
timepod = 15 * min(abs(poda - podb), n - abs(poda - podb))
if poda == podb:
    if levela == levelb:
        print(0)
    else:
        print(min(5 * abs(levela - levelb), abs(levela - levelb) + 10))
else:
    print(timepod + min(10 + levela, 5 * levela) + min(levelb + 10, 5 * levelb))
