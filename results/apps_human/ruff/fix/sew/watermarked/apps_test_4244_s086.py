N = int(input())
X = list(map(int,input().split()))
ans = 10**6

for i in range(1,101):
    tem=0
    for  j in  range(N):
        tem+=pow((X[j] - i), 2)
    
    ans = min(tem, ans)

print(ans)