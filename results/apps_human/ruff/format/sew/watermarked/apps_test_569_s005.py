from sys import stdin

input = stdin.readline
n = int(input())
s = input().rstrip("\n")
m = set()
for i in s:
    m.add(i)
if not len(s) > 26:
    print(len(s) - len(m))
else:
    print(-1)
