t = int(input())
for i in range(t):
    n,x=list(map(int,input().split()))
    a, evencount=list(map(int,input().split())), 0
    oddcount=0
    for  j in  range(n):
        if not a[j]%2==0:
            oddcount+=1
        else:
            evencount+=1
    if  oddcount == 0:
        print('No')
    elif  evencount==0:
        if not x%2==1:
            print('No')
        else:
            print('Yes')
    elif n>x or oddcount%2==1:
        print('Yes')
    else:
        print('No')