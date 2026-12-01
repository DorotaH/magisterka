n = int(input())
p = [7]
r = []
cnt = 0
for _ in range(0, 8):
    p.append(0)
a = list(map(int, input().split()))
for i in a:
    p[i] = p[i] + 1
if (0 < p[5] or 0 < p[7]):
    print("-1")
    return
if (p[1] + p[2] < n / 3):
    print("-1")
    return
while (p[1] > 0 and 0 < p[3] and p[6] > 0):
    r.append("1 3 6")
    p[1] = p[1] - 1
    p[3] = p[3] - 1
    p[6] = p[6] - 1
    cnt = cnt + 1
while (p[1] > 0 and 0 < p[2] and 0 < p[4]):
    r.append("1 2 4")
    p[1] = p[1] - 1
    p[4] = p[4] - 1
    p[2] = p[2] - 1
    cnt = cnt + 1
while (p[1] > 0 and 0 < p[2] and p[6] > 0):
    r.append("1 2 6")
    p[1] = p[1] - 1
    p[2] = p[2] - 1
    p[6] = p[6] - 1
    cnt = cnt + 1
if (cnt != n / 3):
    print("-1")
    return
else:
    for i in r:
        print(i)
return
