n, a, x, b, y = list(map(int, input().split()))
z1, z2 = a, b
import sys

while 1:
    if z1 == z2:
        print("YES")
        return
    if x == z1 or y == z2:
        print("NO")
        return
    z1 = 1 + (z1 % n)
    if z2 == 1:
        z2 = n
    else:
        z2 -= 1
