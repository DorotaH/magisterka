n,m = map(int,input().split())
ans = list()
for i in range(m):
    a,b=map(int,input().split())
    ans.append(a)
    ans.append(b)

for j in range(1,1+n):
    print(ans.count(j))