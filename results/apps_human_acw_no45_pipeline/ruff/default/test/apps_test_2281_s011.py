import sys

input = sys.stdin.readline
n = int(input())
a = list(range(1, n, 2))
if n % 2 == 0:
    a = a + a[::-1]
    b = list(range(2, n, 2))
    a = a + [n] + b + [n] + b[::-1]
else:
    a = a + [n] + a[::-1] + [n]
    b = []
    for i in range(2, n, 2):
        b.append(i)
    a = a + b + b[::-1]
print(*a)
