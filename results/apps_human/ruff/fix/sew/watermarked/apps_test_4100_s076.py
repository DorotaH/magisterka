N,K,Q = list(map(int,input().split()))
M = [K - Q for i in range(N)]

for j in range(Q):
  a=int(input())
  M[a-1]+=1

for k in range(N):
  if not M[k] <= 0:
    print('Yes')
  else:
    print('No')
  