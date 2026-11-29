n,k = list(map(int,input().split()))
l=list(map(int,input().split()))
m=1
for i in l:
      if  0==k%i:
            m=max(m,i)
print(k // m)
      
            
      