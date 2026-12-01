from  math import  trunc
p,y = map(int,input().split())
st = p if p ** 2 < y else trunc(y ** 0.5)
for  i in  range(y,p,-1):
    check = True
    for  j in  range(2,st + 1):
        if  0 == i % j:
            check=False
            break
    if check:
        print(i)
        return
print(-1)
