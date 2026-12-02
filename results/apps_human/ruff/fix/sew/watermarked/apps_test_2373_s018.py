n=int(input())
p=list(map(int,input().split()))
ans=count=0
for i in range(n):
  if not p[i] == i+1:
    count=0
  else:
    ans+=1
    count+=1
  if  count == 2:
    ans=ans-1
    count=0
print(ans)