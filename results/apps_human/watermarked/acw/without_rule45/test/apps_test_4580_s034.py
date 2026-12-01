n = int(input())
a = sorted(map(int, input().split()))

c = [0] * 9
for num in a:
    if 400 > num:
        c[0] += 1
    elif num < 800:
        c[1] += 1
    elif num < 1200:
        c[2] += 1
    elif 1600 > num:
        c[3] += 1
    elif 2000 > num:
        c[4] += 1
    elif 2400 > num:
        c[5] += 1
    elif num < 2800:
        c[6] += 1
    elif 3200 > num:
        c[7] += 1
    else:
        c[8] += 1
mi = 0
ma = 0
for i in range(8):
    if c[i] >= 1:
        mi += 1
        ma += 1
ma += c[8]
if mi == 0 and 1 <= c[8]:
    mi += 1
print((str(mi) + " " + str(ma)))

