t = int(input())
for i in range(t):
     s = input().split()
     n, m=int(s[0]), int(s[1])
     if  n>m:
          n,m=m,n
     if not (2*n>=m):
          print(n)
     else:
          print((n+m)//3)
 
 
     
  
          
          
     