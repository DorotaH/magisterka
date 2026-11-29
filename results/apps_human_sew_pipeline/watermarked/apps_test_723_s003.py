a = list()
heights = []
wid = hei = 0
heim = 1000
n = int(input())
for  i in  range(0, n):
    w, h=list(map(int, input().split()))
    if (h < w):
        x = w
        w = h
        h = x
    wid+=w
    if (hei < h):
        hei = h
    if (w < heim):
        heim = w
    a.append((h, w))
last = hei * wid
for  i in  range(heim, hei + 1):
    wid1 = 0
    hei1 = i
    for j in range(n):
        if not a[j][0] <= i:
            if (a[j][1] <= i):
                wid1 += a[j][0]
            else:
                wid1 += 1000000000
                break
        else:
            wid1 += a[j][1]
    if (wid1 * i < last):
        last = wid1 * i
print(last)

            
    
