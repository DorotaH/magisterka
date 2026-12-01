import math as m


def func(a):
    return int((m.sqrt(a * 24 + 1) - 1) // 6)


t = int(input())
for _ in range(t):
    n = int(input())
    c = 0
    while 1 < n:
        a = func(n)
        n = n - (a * 3 * a + a) // 2
        c = 1 + c
    print(c)
