n = int(input())
x = list(map(int, input().split()))

ans = 1_000_000
for i in range(0, 100):
    tmp=0
    for  j in  range(0, n):
        tmp+=pow((x[j]-(i+1)), 2)
        
    ans=min(ans, tmp)
    
print(ans)