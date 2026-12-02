a,b,c=list(map(int,input().split()))

ans="NO"
for i in range(b+1):
  for j in range(a+1):
    if a*i == b*j+c:
      ans="YES"
      break
      
print(ans)
