import sys


def mp():
    return list(map(int, sys.stdin.readline().split()))


n, a = int(input()), sorted(list(mp()))
w, i = 0, 1
b, j = 0, 2
for x in range(n // 2):
    w += abs(a[x] - i)
    b += abs(a[x] - j)
    i = i + 2
    j = j + 2
print(min(w, b))
