n=int(input())
d=list(map(int,input().split()))

sum = 0
for i in range(n):
    for  j in  range(1+i,n):
        sum+=d[j]*d[i]

print(sum)