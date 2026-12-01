import math as m

r = 0

for _ in range(0, int(input())):
    k, a = [int(x) for x in input().split()]

    e = 0
    v = 1

    while a > v:
        v = v * 4
        e = e + 1

    if e + k > r:
        r = e + k

    if 1 + k > r:
        r = 1 + k

print(r)
