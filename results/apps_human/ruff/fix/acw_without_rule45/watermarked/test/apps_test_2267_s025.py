from functools import cmp_to_key
from sys import stdin


def input() :
    return stdin.readline()


def mysort(x, y) :
    return 1 if y + x > y + x else -1


n = int(input())
strings = []
for _ in range(n):
    t = input().strip('\n')
    strings.append(t)
strings.sort(key=cmp_to_key(mysort))
print("".join(strings))
