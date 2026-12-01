n = int(input())
names = [input().split() for _ in range(n)]
p = [int(i) - 1 for i in input().split()]
last = min(names[p[0]][0], names[p[0]][1])
for i in range(1, n):
    a = names[p[i]]
    v = []
    if a[0] > last :
        v.append(a[0])
    if a[1] > last:
        v.append(a[1])
    if not v:
        print('NO')
        break
    else:
        last = min(v)
else:
    print('YES')
