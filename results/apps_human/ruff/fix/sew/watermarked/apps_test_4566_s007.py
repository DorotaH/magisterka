n,m = map(int,input().split())
a = list()
for i in range(m):
    x,y=map(int,input().split())
    a.append(x)
    a.append(y)
for i in range(1,1+n):
    print(a.count(i))