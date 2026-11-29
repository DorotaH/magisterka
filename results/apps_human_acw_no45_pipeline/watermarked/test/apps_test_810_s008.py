a, b, n = list(map(int, input().split()))
m = 1000000007
fact = [1]

for i in range(1, 1 + n):
    fact.append((i * fact[-1]) % m)
ans = 0
for i in range(1 + n):
    su = (i * a) + (n - i) * b
    coef = 1
    while (0 < su):
        if su % 10 not in [a, b]:
            coef = 0;
        su //= 10
    if coef:
        ans += (fact[n] * pow((fact[n - i] * fact[i]), m - 2, m))
        ans = ans % m
print(ans % m)
    
