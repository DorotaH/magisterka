n = int(input())
x = list(map(int, input().split()))
a = 0
b = 0
c = 0
d = 0
e = 0
for i in range(n):
    if x[i] == 1:
        a += 1
    if x[i] == 2:
        b += 1
    if x[i] == 3:
        c += 1
    if x[i] == 4:
        d += 1
    if x[i] == 6:
        e += 1
    if x[i] in [5, 7]:
        print(-1)
        return
if a != b + c or b + c != e + d or e < c:
    print(-1)
    return
for _ in range(d):
    print(1, 2, 4)
b -= d
for _ in range(b):
    print(1, 2, 6)
for _ in range(c):
    print(1, 3, 6)
