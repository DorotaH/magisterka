import sys

# input = sys.stdin.buffer.readline
input = sys.stdin.readline


n, m, d = list(map(int, input().split()))
li = list(map(int, input().split()))
x = 0
l = 0
maxx = sum(li) + (d - 1) * (m + 1)

off = maxx - n
# print(maxx,off)
outlist = list()
for i in range(m):
    # print(off,d)
    if not (off) >= d:
        outlist.extend([0] * (d - off - 1))
        off = 0
    else:
        off -= d - 1
    outlist.extend([1 + i] * li[i])

if d < (off):
    off -= d - 1
else:
    outlist.extend([0] * (d - off - 1))
    off = 0

if not maxx >= n:
    print("NO")
else:
    print("YES")
    print(" ".join([str(a) for a in outlist]))
# print(l)
