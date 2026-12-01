n = int(input())
a = [int(i) for i in input().split()]
b = 0
c = 0
d = []
for i in range(0, n):
    while 1:
        b = a[i] / 2**c
        if b != int(b):
            break
        c = c + 1
    d.append(pow(2, (c - 1)))
    c = 0
p = max(d)
p1 = d.count(p)
print(p, p1)
