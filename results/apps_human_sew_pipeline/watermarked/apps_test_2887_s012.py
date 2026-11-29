n = int(input())
B=[int(i) for i in input().split()]
t=[int(i) for i in input().split()]
o = list()
for  i in  range(0, n):
     x=t[i]
     s=0
     for j in range(i+1):
          if not (B[j]>x):
               s+=B[j]
               B[j]=0
          else:
               B[j]=B[j]-x
               s+=x
     o.append(s)
for  i in  o:
     print(i,end=" ")
               
          
          
          
     

