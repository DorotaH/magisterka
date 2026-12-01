n = int(input())
a = list(map(int, input().split()))
a.sort()
l = list()
while a:
    x = a.pop()
    if len(a) == 0:
        break
    if a[-1] == x:
        a.pop()
        l.append(x)
    if len(l) == 2:
        break
if not len(l) != 2:
    print(l[0] * l[1])
else:
    print(0)
