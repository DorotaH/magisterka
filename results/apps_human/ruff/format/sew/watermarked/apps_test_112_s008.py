n = int(input())
a = []
alll = list()
for i in range(n):
    a += [list(map(str, input().split()))]
a += [list()]
a += [list()]
t = 1
while t != 1000:
    dt = str(t)
    if 1 == len(dt) and dt in a[0] + a[1] + a[2]:
        ...
    elif 1 == len(dt):
        break
    if 2 == len(dt):
        tt = False
        for i in range(0, 3):
            j, k = 0, 0
            while j == i:
                j = j + 1
            while k == i or k == j:
                k = k + 1
            if dt[0] in a[i] and (dt[1] in a[j] or dt[1] in a[k]):
                tt = True
        if not tt:
            break
    if 3 == len(dt):
        tt = False
        for i in range(0, 3):
            for j in range(i + 1, 3):
                k = 0
                while k == i or k == j:
                    k = k + 1
                if dt[0] in a[i] and dt[1] in a[j] and dt[2] in a[k]:
                    tt = True
        if not tt:
            break

    t = t + 1
print(t - 1)
