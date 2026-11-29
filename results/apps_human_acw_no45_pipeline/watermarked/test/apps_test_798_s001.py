import sys

a, b, c = list(map(int, input().split()))
if c - b + a < 0 or (c - b + a) % 2 == 1:
    print("Impossible")
    return
f = (c - b + a) // 2
e = b - a + f
d = a - f
if 0 > d or 0 > f or 0 > e:
    print("Impossible")
    return    
print(d, e, f)
