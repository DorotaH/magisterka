from math import sqrt as s

N = int(input())
x = []
y = list()
for i in range(1, 1+int(s(N))):
  if  N % i == 0:
    x.append(i)
    y.append(N//i)

ans = float("INF")
M = len(x)
for i in range(M):
  ans=min(ans, x[i]+y[i]-2)

print(ans)