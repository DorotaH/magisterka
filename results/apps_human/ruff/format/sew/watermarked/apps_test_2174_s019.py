n = int(input())
p = input().split()
a = list()
for i in range(0, n):
    a.append(int(p[i]))
    i += 1
a.sort()
c = 0
for i in range(0, n):
    c = c + abs((1 + i) - a[i])
print(c)
