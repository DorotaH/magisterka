a = []
heights = []
wid = 0
hei = 0
heim = 1000
n = int(input())
for _ in range(n):
    w, h = list(map(int, input().split()))
    if (h < w):
        x = w
        w = h
        h = x
    wid += w
    hei = max(hei, h)
    heim = min(heim, w)
    a.append((h, w))
last = hei * wid
for i in range(heim, hei + 1):
    wid1 = 0
    hei1 = i
    for j in range(0, n):
        if i >= a[j][0]:
            wid1 += a[j][1]
        else:
            if (i >= a[j][1]):
                wid1 += a[j][0]
            else:
                wid1 += 1000000000
                break
    if (i * wid1 < last):
        last = i * wid1
print(last)
    
