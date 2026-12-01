import sys

read = lambda: sys.stdin.readline().rstrip()
readi = lambda: int(sys.stdin.readline())
writeln = lambda x: sys.stdout.write(str(x) + "\n")
write = lambda x: sys.stdout.write(x)
n, m = list(map(int, read().split()))
s = read()
t = read()

mcnt = -1
midx = -1
for i in range(m - n + 1):
    cnt = 0
    for j in range(0, n):
        if t[j + i] == s[j]:
            cnt += 1
    if mcnt < cnt:
        mcnt = cnt
        midx = i


k = 0
pos = []
for i in range(n):
    if t[midx + i] != s[i]:
        k = k + 1
        pos.append(str(1 + i))

writeln(k)
if k:
    writeln(" ".join(pos))
