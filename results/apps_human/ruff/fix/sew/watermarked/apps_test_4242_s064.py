a,b,k = map(int,input().split())
ans = list()
for i in range(1,1+a):
    for  j in  range(1,1+b):
        if(j==i and  a%i == 0 and  b%j == 0):
            ans.append(i)
print(ans[-k])