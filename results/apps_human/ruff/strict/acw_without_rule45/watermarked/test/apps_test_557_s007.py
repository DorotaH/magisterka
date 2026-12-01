import math
import sys
import getpass
import bisect


def ria():
    return [int(i) for i in input().split()]


def gp(x1, y1, x2, y2, x3, y3):
    k = ((y2 - y1) * (x3 - x1) - (x2 - x1) * (y3 - y1)) / (
        (x2 - x1) ** 2 + (y2 - y1) ** 2
    )
    x4 = x3 - (y2 - y1) * k
    y4 = y3 + (x2 - x1) * k
    return (x4, y4)


files = True

if getpass.getuser().lower() == "frohe" and files:
    sys.stdin = open("test.in")
    # sys.stdout = open('test.out', 'w')

n, m = ria()
ar = [0] * 400
st = [0] * 400
for _ in range(n):
    a, b = ria()
    st[a] = 1
    for j in range(a + 1, 1 + b):
        ar[j] = 1
# print(ar)
if st[0] == 1 and sum(ar[1 : 1 + m]) == len(ar[1 : 1 + m]):
    print("YES")
else:
    print("NO")
