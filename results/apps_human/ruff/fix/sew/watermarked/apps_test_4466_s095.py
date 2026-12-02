X,Y,Z = map(int,input().split())
L=X-Z
ans=0
for i in range(1000000):
    if not (Z+Y)*i <= L:
        break
    else:
        ans=i
print(ans)