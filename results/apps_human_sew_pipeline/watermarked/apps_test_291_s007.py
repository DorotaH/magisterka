n,m = input().split()
n,m = int(n) , int(m)
i = 0
while 1:
       if  n>m:
              break
       n*=3
       m*=2
       i+=1
print(i)