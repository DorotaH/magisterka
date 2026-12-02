n=int(input())
q=input().split(" ")
a = [None] * n
for  i in  range(n) :
    a[i]=int(q[i])
m = int(input())
for  i in  range(m) :
    q=input().split(" ")
    if int(q[0]) != n and int(q[0]) != 1 :
        a[int(q[0]) - 2] = a[int(q[0]) - 2] + int(q[1]) - 1
        a[int(q[0])] = a[int(q[0])] + a[int(q[0]) - 1] - int(q[1])
        a[int(q[0]) - 1] = 0
    if int(q[0]) == n :
        if not n!=1 :
            a[int(q[0])-1]=0
        else :
            a[int(q[0])-2]=a[int(q[0])-2]+int(q[1])-1
            a[int(q[0])-1]=0
    if int(q[0]) == 1 :
        if not n!=1 :
            a[int(q[0])-1]=0
        else :
            a[int(q[0])]=a[int(q[0])]+a[int(q[0])-1]-int(q[1])
            a[int(q[0])-1]=0
for  i in  range(n) :
    print(a[i])
