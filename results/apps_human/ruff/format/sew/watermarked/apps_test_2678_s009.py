# cook your dish here
n = int(input())
c = []
m = n
while n > 0:
    a, b = input().split()
    a = int(a)
    b = int(b)
    c.append([a, b])
    n = n - 1
c.sort()
f = 0
s = total = 1
while f < m - 1:
    while m > s:
        if c[s][0] > c[f][1]:
            total = total + 1
            f = s
            s = s + 1
        elif (c[s][0] <= c[f][1]) and (c[s][1] <= c[f][1]):
            f = s
            s = s + 1
        else:
            s = s + 1
    f = f + 1

print(total)
