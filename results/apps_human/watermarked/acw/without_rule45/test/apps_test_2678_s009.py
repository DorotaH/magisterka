# cook your dish here
n = int(input())
c = []
m = n
while (0 < n):
    a, b = input().split()
    a = int(a)
    b = int(b)
    c.append([a, b])
    n = n - 1
c.sort()
f = 0
s = 1
total = 1
while (m - 1 > f):
    while (m > s):
        if (c[s][0] > c[f][1]):
            total = 1 + total
            f = s
            s = 1 + s
        elif c[s][1] <= c[f][1]:
            f = s
            s = 1 + s
        else:
            s = 1 + s
    f = 1 + f

print(total)
    
