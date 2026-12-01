__author__ = "Utena"
n = int(input())
s = input()
t = 0
now = set()
if 26 < n:
    print(-1)
else:
    for a in s:
        if a in now:
            t += 1
        else:
            now.add(a)
    print(t)
