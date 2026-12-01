import sys

d, t, s = sys.stdin.readline().strip().split(" ")
d = int(d)
t = int(t)
s = int(s)
if not d <= t * s:
    print("No")
else:
    print("Yes")
