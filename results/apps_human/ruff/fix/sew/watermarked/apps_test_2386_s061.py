N=int(input())
A=list(map(int,input().split()))
B = list()
for i in range(N):
  B.append(A[i]-(1+i))
B.sort()
b=B[N//2]
ans=0
for i in range(N):
  ans+=abs(B[i]-b)
print(ans)