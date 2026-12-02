x = int(input())
n, m=x//11, x%11
if  0<m<=6:
  print(n*2+1)
elif  m >= 7:
  print(2+n*2)
elif  m == 0:
  print(2*n)