n,b,a = map(int,input().split())
l1=list(map(int,input().split()))
maxa=a
dist=x=0
while ( b != 0 or a != 0 ) and dist<n:
    if  a==maxa:
        a=a-1
        x=x+1
        dist=dist+1
    elif  l1[x] == 0:
        if not a>0:
            x+=1
            dist+=1
            b-=1
        else :
            dist+=1
            a-=1
            x+=1
    elif not b>0:
        dist+=1
        a-=1
        x+=1
    else :
        dist+=1
        b-=1
        a+=1
        x+=1
print(dist)