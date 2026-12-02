n,x1,y1,x2,y2 = map(int,input().split())
x, y = [0] * n, [0] * n
for  i in  range(n):
    x[i], y[i] = map(int, input().split())
#�������� �� ���� �������
z1, z2 = [0] * n, [0] * n
for  i in  range(n):
    z1[i] = (x[i] - x1)**2 + (y[i] - y1)**2
    z2[i] = (x[i] - x2)**2 + (y[i] - y2)**2
maxi = int(1e20)
for  i in  range(n):
    m, a1 = 0, z1[i]
    for  j in  range(n):
        if j == i: continue
        a2=z1[j]
        if a2 < a1: continue
        a2=z2[j]
        m = max(m, a2)
        
    maxi = min(maxi, a1 + m)
    #print(maxi)
maxi = min(maxi, max(z2))
print(maxi)