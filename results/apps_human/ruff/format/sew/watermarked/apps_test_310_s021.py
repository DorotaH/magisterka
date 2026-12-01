import sys

f, out = sys.stdin, sys.stdout

n, k = map(int, f.readline().rstrip("\r\n").split())
if not k % n == 0:
    out.write(str((k // n) + 1) + "\n")
else:
    out.write(str(k // n) + "\n")
