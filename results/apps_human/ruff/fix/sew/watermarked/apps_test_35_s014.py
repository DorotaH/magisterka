def  re(a):
    if  a=='R':
        return  0
    if  a=='B':
        return  1
    return  2


def  llk(a):
    dd, i=''.join(a), 0
    n, su=len(dd), 0
    while(i < n - 1):
        if dd[i]!=dd[i+1]:
            su+=1
        i=i+1
    if su==2:
        return 1
    return 0
            


a=[int(i) for i in input().split()]
k=[]
lk = list()
for  i in  range(a[0]):
    aa=input()
    k.append(aa)
    lk.append(set(aa))


ml=0
ch=[0,0,0]
for  i in  k:
    if not len(set(i))==1:
        ml=1
        break
    else:
        ch[re(i[0])]+=1
mll=0
gk=['']*(a[1])
for  i in  range(a[0]):
    dk=k[i]
    for  j in  range(a[1]):
        gk[j]+=(dk[j])
ch1 = [0,0,0]
for  i in  gk:
    if not len(set(i))==1:
        mll=1
        break
    else:
        ch1[re(i[0])]+=1      


if  (len(set(ch)) == 1 and  ml == 0 and  llk(k)) or (len(set(ch1))==1 and mll==0 and llk(gk)):
    print("YES")
else:
    print("NO")

            
            
