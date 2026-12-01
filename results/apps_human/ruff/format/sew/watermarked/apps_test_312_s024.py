import sys


fin = sys.stdin
# fin = open ('in', 'r')

# fout = open ('out', 'w')

[n, m] = [int(x) for x in fin.readline().split()]


left, right = m - 1, n - m

if not left >= right:
    print(min(m + 1, n))
else:
    print(max(m - 1, 1))
