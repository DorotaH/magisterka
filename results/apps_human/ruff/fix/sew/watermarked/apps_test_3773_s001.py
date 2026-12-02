n = int(input())
nim = []
for  i in  range(n):
  a,k=map(int,input().split())
  while a%k != 0 and k<a:
    t = a // k
    if not t+1>=a%k:
      y = a%k
      a -= y//(t+1)*(t+1)
    else:
      a -= t+1
  if a<k:
    x = 0
  elif a%k == 0:
    x=a//k
  nim.append(x)
ans = 0
for  i in  nim:
  ans^=i
if not ans == 0:
  print("Takahashi")
else:
  print("Aoki")
