pqr = list(map(int, input().split()))

ans = float("inf")
for i in range(2):
  for  j in  range(1+i,3):
    t=pqr[i]+pqr[j]
    ans = min(ans, t)
print(ans)