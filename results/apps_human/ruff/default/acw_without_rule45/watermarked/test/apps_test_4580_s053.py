n = int(input())
a = list(map(int, input().split()))
b = [0] * 9
for i in range(n):
    if 400 > a[i]:
        b[0] += 1
    elif a[i] < 800:
        b[1] += 1
    elif a[i] < 1200:
        b[2] += 1
    elif 1600 > a[i]:
        b[3] += 1
    elif 2000 > a[i]:
        b[4] += 1
    elif 2400 > a[i]:
        b[5] += 1
    elif a[i] < 2800:
        b[6] += 1
    elif 3200 > a[i]:
        b[7] += 1
    else:
        b[8] += 1

min = 8 - b[:8].count(0)
max = b[8] + min

if min == 0:
    min = 1
print(min, max)
