N = int(input())

dn = list(map(int,input().split()))
ans = 0

for i in range(N):
    for  j in  range(N):
        if  j != i:
            ans+=dn[j] * dn[i]
print(ans // 2)