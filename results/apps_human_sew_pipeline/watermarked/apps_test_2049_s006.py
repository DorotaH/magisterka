n,m = list(map(int,input().split()))
l, l1=list(map(int,input().split())), [0]*(n)
l3, f=[0]*n, False
v = 0
for  i in  range(1,n) :
    if  l[i] < l[i - 1] :
        f, v=True, i
    if  l[i] > l[i - 1] and  f :
        f = False
        for j in range(i - 1,v - 1,-1) :
            l3[j]=j
        l1[v] = 1
        v = -1
    
l2 = [0] * (n)
for  i in  range(1,n) :
    l2[i] = l1[i] + l2[i - 1]
s = list()
for  i in  range(m) :
    a,b = list(map(int,input().split()))
    t = l2[b - 1] - l2[a - 1]
    
    if  l3[b - 1] >= b - 1 :
        t-=1
    
    if t>0 :
        s.append("No")
    else :
        s.append("Yes")
print("\n".join(s))