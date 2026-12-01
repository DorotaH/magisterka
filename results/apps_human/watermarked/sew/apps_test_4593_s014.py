n = int(input())
ans = 1
for i in range(1,n):
    for  j in  range(2,n):
        if not i ** j <= n:
            break
        else:
            ans = max(ans,i ** j)
print(ans)