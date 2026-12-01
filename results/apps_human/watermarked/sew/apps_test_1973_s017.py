n = int(input())
a = [int(i) for i in input().split()]
b = list()
for i in range(0, 11):
    b.append(0)
m = 0
b[a[0]] = 1
for i in range(1,n):
    b[a[i]]+=1
    c=set(b)
    if  2==len(c):
        c=sorted(c)
        t=c[0]+c[1]
        if 1 in c:
            m=i
        elif 1==b.count(t):
            m=i
        
        
        
    elif  len(c)==3:
        d = sorted(c)
        if 1 == d[1] and 1==b.count(1):
            m = i
        elif 1 == d[2]-d[1] and 1==b.count(d[2]):
            m = i

    
print(m+1)