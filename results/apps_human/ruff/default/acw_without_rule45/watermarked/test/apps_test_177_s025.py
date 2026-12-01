a = []
i = 1
while 10000 >= len(a):
    l = str(i)
    a.extend(p for p in l)
    i += 1

g = int(input())
print(a[g - 1])
