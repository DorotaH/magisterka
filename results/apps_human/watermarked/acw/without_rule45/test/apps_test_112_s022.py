c = [0 for _ in range(1000)]
n = int(input())
cc = []
for _ in range(n):
    a = list(map(int, input().strip().split(' ')))
    for j in a:
        c[j] = 1
    cc.append(a)
if n == 1:
    for i in range(1, 1000):
        if (c[i] == 0):
            break
    print(i - 1)
elif n == 2:
    a = cc[0]
    b = cc[1]
    for i in a:
        for j in b:
            c[i * 10 + j] = 1
            c[10 * j + i] = 1
    for i in range(1, 1000):
        if (c[i] == 0):
            break
    print(i - 1)
elif n == 3:
    a = cc[0]
    b = cc[1]
    d = cc[2]

    for i in a:
        for j in b:
            c[i * 10 + j] = 1
            c[10 * j + i] = 1
    for i in a:
        for j in d:
            c[i * 10 + j] = 1
            c[10 * j + i] = 1
    for i in d:
        for j in b:
            c[i * 10 + j] = 1
            c[10 * j + i] = 1
    for i in a:
        for j in b:
            for k in d:
                c[i * 100 + 10 * j + k] = 1
                c[i * 100 + k * 10 + j] = 1
                c[100 * j + i * 10 + k] = 1
                c[100 * j + i + k * 10] = 1
                c[100 * k + i * 10 + j] = 1
                c[100 * k + 10 * j + i] = 1

    for i in range(1, 1000):
        if (c[i] == 0):
            break
    print(i - 1)

