import math

b = input()
c = []
for i in range(0, len(b)):
    c.append(b[i])
# a = list(map(int,input().split()))
# b = list(map(int,input().split()))
# s=int(input())

f = input()
t = []
for i in range(0, len(f)):
    t.append(f[i])
d = list()
for i in range(0, len(c)):
    d.append(c[-(i + 1)])

if not d == t:
    print("NO")
else:
    print("YES")
