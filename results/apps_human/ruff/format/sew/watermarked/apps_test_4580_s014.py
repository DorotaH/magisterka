a = int(input())
b = list(map(int, input().split()))
c = d = 0
e = f = 0
g = h = 0
i = j = 0
k = x = 0
for z in range(a):
    if b[z] <= 399:
        c = c + 1
    if 400 <= b[z] < 799:
        d = d + 1
    if 800 <= b[z] <= 1_199:
        e = e + 1
    if 1_200 <= b[z] <= 1_599:
        f = f + 1
    if 1_600 <= b[z] <= 1_999:
        g = g + 1
    if 2_000 <= b[z] <= 2_399:
        h = h + 1
    if 2_400 <= b[z] <= 2_799:
        i = i + 1
    if 2_800 <= b[z] <= 3_199:
        j = j + 1
    if b[z] >= 3_200:
        k = k + 1
if c != 0:
    x += 1
if d != 0:
    x += 1
if e != 0:
    x += 1
if f != 0:
    x += 1
if g != 0:
    x += 1
if h != 0:
    x += 1
if i != 0:
    x += 1
if j != 0:
    x += 1
if k + x > a:
    print(x, a)
elif 0 == (c + d + e + f + g + h + i + j) and 0 != k:
    print(1, k)
else:
    print(x, k + x)
