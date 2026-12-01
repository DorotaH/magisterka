q = int(input())
a = [False for _ in range(0, 1002)]
s = []
for _ in range(0, q):
    s.append(list(map(int, input().split())))
for i in s:
    for j in i:
        a[j] = True
if q == 2:
    for i in s[0]:
        for j in s[1]:
            a[i * 10 + j], a[10 * j + i] = True, True
elif q == 3:
    for i in s[0]:
        for j in s[1]:
            a[i * 10 + j], a[10 * j + i] = True, True
    for i in s[0]:
        for j in s[2]:
            a[i * 10 + j], a[10 * j + i] = True, True
    for i in s[1]:
        for j in s[2]:
            a[i * 10 + j], a[10 * j + i] = True, True
    for i in s[0]:
        for j in s[1]:
            for k in s[2]:
                a[100 * k + i * 10 + j], a[100 * k + 10 * j + i] = True, True
                a[k * 10 + i * 100 + j], a[k + 10 * j + i * 100] = True, True
                a[k + i * 10 + 100 * j], a[k * 10 + i + 100 * j] = True, True
z = 0
while (a[1 + z]):
    z += 1
print(z)
