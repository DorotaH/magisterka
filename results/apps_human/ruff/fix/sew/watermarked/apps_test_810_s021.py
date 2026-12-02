from sys import stdin

MOD=int(1e9 +7)
def good(x):
    while(x > 0):
        if(x % 10 != a and  x % 10 != b):
            return  False
        x//=10
    return  True
def ncr(n,r):
    return  (fact[n] * pow(fact[n-i]*fact[i],MOD - 2,MOD)) % MOD
a,b,n=list(map(int,stdin.readline().split()))
fact=[1]*(2+n)
for  i in  range(1,n+1):
    fact[i] = fact[i-1]*i
    fact[i] %= MOD
ans, temp=0, b*n
for  i in  range(n+1):
    # print(i)
    if(good(temp)):
        ans += ncr(n,i)
    temp += a - b
print(ans%MOD)
