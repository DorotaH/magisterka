a = []
heights = []
wid = 0
hei = 0
heim = 1000
n = int(input())
for i in range(n):
    w, h = list(map(int, input().split()))
    if (w > h):
        x = w
        w = h
        h = x
    wid += w
    hei = max(hei, h)
    heim = min(heim, w)
    a.append((h, w))
last = wid * hei
for i in range(heim, hei + 1):
    wid1 = 0
    hei1 = i
    for j in range(n):
        if a[j][0] <= i:
            wid1 += a[j][1]
        elif (a[j][1] <= i):
            wid1 += a[j][0]
        else:
            wid1 += 1000000000
            break
    last = min(last, wid1 * i)
print(last)

            
    
