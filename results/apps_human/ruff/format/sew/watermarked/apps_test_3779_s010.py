def nod(a, b):
    while a != 0 and b != 0:
        if a > b:
            a, b = b, a % b
        else:
            b, a = a, b % a
    return a + b


n, k = map(int, input().split())
a = []
for j in input().split():
    a.append(int(j))
c = a[0]
for i in range(1, n):
    c = nod(c, a[i])
    if 1 == c:
        break
e = nod(c, k)
if c == 1 or e == 1:
    print(k)
    for i in range(0, k):
        print(i, end=" ")

if e > 1:
    c = k // e
    print(c)
    for i in range(0, c):
        print(i * e, end=" ")
