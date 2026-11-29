from math import factorial as fct 

MOD = 7 + 10**9


def c(n, k):
    return fct(n) // (fct(n - k) * fct(k))
 

def check(val, a, b):
    while val > 0:
        if val % 10 in [a, b]:
            val = val // 10
        else:
            return False
    return True


a, b, n = list(map(int, input().split()))
f = [1]
f.extend(i * f[-1] % MOD for i in range(1, 1 + n))
ans = 0

for i in range(1 + n):
    if check(i * a + (n - i) * b, a, b):
        ans += pow(f[n - i] * f[i], MOD - 2, MOD)
        ans %= MOD

print((f[n] * ans) % MOD)
