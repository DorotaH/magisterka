n = int(input())
a = list(map(int, input().split()))
minn = 10_000_000
for i in range(n):
    summ=0
    for  j in  range(n):
        summ+=2*a[j]*(abs(j)+abs(j-i)+abs(i))
    minn = min(minn, summ)
print(minn)