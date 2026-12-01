n = int(input())
import math as m

if 4 > n:
    print((1))
    return

perfect = 1
for b in range(2, 1 + int(n**0.5)):
    p = int(m.log(n, b))
    x = b ** (1 + p)
    if x > n:
        x = b**p
    perfect = max(perfect, x)
    # print(b,x)
    if perfect == n:
        break

print(perfect)
