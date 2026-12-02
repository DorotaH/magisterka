import sys

read = lambda: sys.stdin.readline().rstrip()
readi = lambda: int(sys.stdin.readline())
writeln = lambda x: sys.stdout.write("\n" + str(x))
write = lambda x: sys.stdout.write(x)
n, m = list(map(int, read().split()))
s, t = read(), read()

mcnt, midx = -1, -1
for i in range(m - n + 1):
    cnt = sum(bool(s[j] == t[i + j])
          for j in range(n))
    if cnt > mcnt:
        mcnt = cnt
        midx = i


k = 0
pos = []
for i in range(n):
    if s[i] != t[i + midx]:
        k += 1
        pos.append(str(i + 1))

writeln(k)
if k:
    writeln(' '.join(pos))
