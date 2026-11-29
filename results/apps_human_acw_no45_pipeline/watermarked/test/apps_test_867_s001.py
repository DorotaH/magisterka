import sys, math


def rnd(x):
    a = int(x)
    b = x - a
    if 0.5 <= b:
        a += 1
    return (a)


n = int(input())
print(rnd(n / 2))
