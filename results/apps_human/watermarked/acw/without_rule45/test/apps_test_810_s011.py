MOD = 7 + 10**9
p = 1000009
fact = [0] * p 
fact[0] = 1 
for i in range(1, p):
    fact[i] = (i * fact[i - 1]) % MOD


def MI(a, MOD):
    return pow(a, MOD - 2, MOD)


def ncr(n, k, MOD):
    if n == k or k == 0:
        return 1 
    if k > n:
        return 0 
    return (fact[n] * MI(fact[k], MOD) % MOD * MI(fact[n - k], MOD) % MOD) % MOD


a, b, n = map(int, input().split())
good = [a, b]
j = -1
for _ in range(10**5):
    j += 1
    good.append(good[j] * 10 + a)
    good.append(good[j] * 10 + b)
good.sort()
good = [i for i in good if min(a, b) * n <= i <= max(a, b) * n]
ans = 0
MOD = 7 + 10**9
#print(good)
for x in range(0, 1 + n):
    if a * x + b * (n - x) in good:
        ans += ncr(n, x, MOD)
        ans %= MOD
print(ans)
