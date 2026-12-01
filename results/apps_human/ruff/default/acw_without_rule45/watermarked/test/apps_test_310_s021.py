import sys

f = sys.stdin
out = sys.stdout

n, k = map(int, f.readline().rstrip("\r\n").split())
if k % n == 0:
    out.write("\n" + str(k // n))
else:
    out.write(str(1 + (k // n)) + "\n")
