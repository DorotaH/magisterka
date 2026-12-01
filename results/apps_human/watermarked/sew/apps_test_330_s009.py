
p,y= [int(x) for x in input().split()]
import  math as  m

for i in range(y, p, -1):
    for  d in  range(2, min( 1+int(m.sqrt(i)), 1+p )):
        if  0 ==i % d:
            break
    else:
        print(i)
        break
else:
    print(-1)