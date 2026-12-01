n = int(input())
used = []
ekv = []
a = []
for i in range(0, n):
    s = list(input())
    a.append(s)
a.sort()

j = 1
t = 0
a.append("dsh")
r = 0
for i in range(0, n - 1):
    r = 0
    for k in range(len(a[i])):
        if a[i][k] in a[1 + i]:
            r = 1
            break
    if 0 == r:
        j += 1

print(j)
