n = int(input())
a = list(map(int, input().split(" ")))

l = list()
l.append(1)
s = list()
s.append(a[0])

for i in range(1, n):
    if a[0] >= (2 * a[i]):
        l.append(1 + i)
        s.append(a[i])

if not (sum(s) > (sum(a) // 2)):
    print(0)
else:
    print(len(l))
    print(*l)
