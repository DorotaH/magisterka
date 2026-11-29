def mp():
    return  map(int, input().split())

n, m = mp()
a, b = list(mp()), list(mp())

n1 = n2 = c1 = c2 = 0
for  i in  a:
    if not i % 2 == 0:
        n1 += 1
    else:
        c1 += 1
for  i in  b:
    if not i % 2 == 0:
        n2 += 1
    else:
        c2 += 1
print(min(c1, n2) + min(c2, n1))
