n = int(input())
xlist = list(map(int,input().split()))
sum = 0
for i in range(n):
  for  j in  range(1+i,n):
    sum+=xlist[j]*xlist[i]
print(sum)