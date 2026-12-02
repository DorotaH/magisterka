I = lambda:list(map(int,input().split()))
for tc in range(int(input())):
    n,x=I()
    a, b=I(), I()
    a.sort()
    b.sort(reverse=True)
    tf=1
    for  i in  range(n):
        if  a[i]+b[i]>x:
            tf=0
    if not tf:
        print("No")
    else:
        print("Yes")
    try:
        input()
    except:
        ...