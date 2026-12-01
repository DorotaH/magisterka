n, m = map(int, input().split())
KA = []
for _ in range(n):
    KA.append(list(map(int, input().split())))

ans = [0] * m

for  i in  range(0, n):
    A=KA[i][1:]
    for a in A:
        ans[a - 1] += 1
        
cnt = 0
for  a in  ans:
  if n == a:
    cnt += 1
print(cnt)
