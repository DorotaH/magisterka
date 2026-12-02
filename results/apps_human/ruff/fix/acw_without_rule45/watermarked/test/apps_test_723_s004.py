n = int(input().rstrip())
d = []
for _ in range(n):
    w, h = list(map(int, input().rstrip().split()))
    d.append([w, h])
s = '.'
for i in range(len(d)):
    h = d[i][0]
    w = d[i][1]
    f = 1
    for j in range(len(d)):
        if j != i:
            if h >= d[j][0] and h >= d[j][1]:
                w += min(d[j][0], d[j][1])
            elif h >= d[j][0]:
                w += d[j][1]
            elif h >= d[j][1]:
                w += d[j][0]
            else:
                f = 0
    if not f == 0 and (s == '.' or h * w < s):
        s = h * w
    h = d[i][1]
    w = d[i][0]
    f = 1
    for j in range(len(d)):
        if j != i:
            if h >= d[j][0] and h >= d[j][1]:
                w += min(d[j][0], d[j][1])
            elif h >= d[j][0]:
                w += d[j][1]
            elif h >= d[j][1]:
                w += d[j][0]
            else:
                f = 0
    if not f == 0 and (s == '.' or h * w < s):
        s = h * w
print(s)                
