N = int(input())
x,y = 0,0
for i in range(N):
  p = 0
  T,A = map(int,input().split())
  if  i == 0:
    x=T
    y=A
    continue
  if  x <= T and  y <= A:
    x=T
    y=A
  elif  x<=T and  y > A:
    if  y%A!=0:
      p=1
    x = T * ((y//A) + p)
    y = A * ((y//A) + p)
  elif  (x > T and  y<=T) or not (x//T+1)<=(y//A+1):
    if  x%T!=0:
      p=1
    y = A * ((x//T) + p)
    x = T * ((x//T) + p)
  else:
    if y%A!=0:
      p=1
    x=T*(y//A+p)
    y=A*(y//A+p)
print(x + y)