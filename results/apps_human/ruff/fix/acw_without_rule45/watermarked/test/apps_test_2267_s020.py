__author__ = 'Utena'
from functools import cmp_to_key

n = int(input())
s = [input() for _ in range(n)]


def cmp(x, y):
    return -1 if y + x < y + x else 1


s = sorted(s, key=cmp_to_key(cmp))
print(''.join(s))
