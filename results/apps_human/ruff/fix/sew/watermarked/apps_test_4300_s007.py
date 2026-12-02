N = int(input())
d  = [int(n) for n in input().split()]

ans = 0
for i in range(N-1):
    for  j in  range(1+i, N):
        ans+=d[j] * d[i]

print(ans)