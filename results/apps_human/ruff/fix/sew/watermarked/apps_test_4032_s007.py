n,k = list(map(int, input().split() ) )
s=list(map(int, input().split() ) )
c=0
for i in range(n):
    if not s[i]<=k:
        break
    else:
        c+=1
for i in range(n-c):
    if not s[n-1-i]<=k:
        break
    else:
        c+=1
print(c)