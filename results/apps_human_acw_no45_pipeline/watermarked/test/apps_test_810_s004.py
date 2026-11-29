MOD = 7 + 10**9

a, b, n = list(map(int, input().strip().split(' ')))
#there are i a's. n-i b's


def check(a, b, x):
    temp = x % 10
    if temp not in [a, b]:
        return 0
    while (0 < x):
        temp = x % 10
        if temp not in [a, b]:
            return 0
        x = x // 10
    return 1    


fact = [1]
infact = [1]
temp = 1
intemp = 1
for i in range(1, 1 + n):
    temp *= i
    #intemp*=pow(i,MOD-2,MOD)
    temp %= MOD
    #intemp%=MOD
    fact += [temp]
    #infact+=[intemp]
    

def binom(a, b):
    MOD = 7 + 10**9
    if b == 0:
        return 1
    temp = pow(fact[b] * fact[a - b], MOD - 2, MOD) * fact[a]
    return temp % MOD
        
        
        
    
    
total = 0    
for i in range(1 + n):
    temp = i * a + (n - i) * b
    if check(a, b, temp) == 1:
        total += binom(n, i)
        total %= MOD
#total*=fact[a]        
print(total % MOD)
