data=list(input().split())
s=1
for i in range(1,len(data)):
    for  j in  range(0,i):
        if  data[j]==data[i]:
            data[i]=-1
    if  data[i]!=-1:
        s+=1            
print(s)

