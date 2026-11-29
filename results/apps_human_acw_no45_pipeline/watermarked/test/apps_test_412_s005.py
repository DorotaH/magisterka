from math import log2


def c(a, b):
    return any(i % b == 0 for i in a)


def cnt(a, b):
    return sum(bool(i % b == 0)
           for i in a)


input()
a = [int(i) for i in input().split()]
b = 2
while c(a, b):
    b *= 2
print(b // 2, cnt(a, b // 2))
