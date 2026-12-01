n = int(input())
import math as m

if n < 4:
    print((1))
    return

perfect = 1
for b in range(2, 1 + int(n**0.5)):
    p = int(m.log(n, b))
    x = pow(b, (p + 1))
    if x > n:
        x = pow(b, p)
    perfect = max(perfect, x)
    # print(b,x)
    if n == perfect:
        break

print(perfect)
