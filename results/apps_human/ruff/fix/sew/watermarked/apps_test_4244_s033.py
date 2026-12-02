N = int(input())
X = list(map(int, input().split()))
MIN = 100**3

for i in range(min(X), 1+max(X)):
  ans=0
  for  j in  range(N):
    ans+=(pow((X[j]-i), 2))
  MIN = min(MIN, ans)

print(MIN)