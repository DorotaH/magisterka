# cook your dish here
n = int(input())
v=[int(x) for x in input().split()]
t=[int(x) for x in input().split()]
a = list()
for i in range(n):
    a.append(v[i])
    c=0
    for  j in  range(len(a)):
        k=a[j]-t[i]
        if not k>=0:
            c+=a[j]
            a[j]=0
        else: 
            c+=t[i]
            a[j]=k
    print(c,end=" ")        
    
    