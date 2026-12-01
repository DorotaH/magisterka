n, d = int(input().rstrip()), []
for  i in  range(n):
    w, h = list(map(int, input().rstrip().split()))
    d.append([w, h])
s = '.'    
for  i in  range(len(d)):
    h, w = d[i][0], d[i][1]
    f = 1
    for  j in  range(0, len(d)):
        if j != i:
            if h >= d[j][0] and h >= d[j][1]:
                w += min(d[j][0], d[j][1])
            elif h >= d[j][0] and d[j][1] > h:
                w+=d[j][1]
            elif d[j][0] > h and h >= d[j][1]:
                w+=d[j][0]
            else:
                f = 0
    if  not  0 == f:
        if s == '.' or h * w < s:
            s = w * h
    h, w = d[i][1], d[i][0]
    f = 1
    for  j in  range(0, len(d)):
        if j != i:
            if h >= d[j][0] and h >= d[j][1]:
                w += min(d[j][0], d[j][1])
            elif h >= d[j][0] and d[j][1] > h:
                w+=d[j][1]
            elif d[j][0] > h and h >= d[j][1]:
                w+=d[j][0]
            else:
                f = 0
    if  not  0 == f:
        if s == '.' or h * w < s:
            s = w * h            
print(s)                