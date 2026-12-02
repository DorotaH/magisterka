n = int(input())
d = list(map(int,input().split()))
ml = list()
for i in range(n):
  for  j in  range(1+i,n):
    ml.append(d[j]*d[i])
print(sum(ml))