import math
from sys import stdin

# stdin=open('input.txt','r')
I = stdin.readline

mod = 1000000007
fact = [1 for _ in range(5 + 1000000)]
for i in range(2, len(fact)):
    fact[i] = i * fact[i - 1]
    fact[i] %= mod

a, b, n = list(map(int, I().split()))
c1 = chr(ord("0") + a)
c2 = chr(ord("0") + b)
# byg=(math.factorial(1000000))
ans = 0

for x in range(0, 1 + n):
    now = a * x + b * n - b * x
    flag = any(c not in [c1, c2] for c in str(now))
    if not flag:
        # print(x,now)
        now = fact[n]
        y = fact[x]
        z = fact[n - x]
        asd = pow(y * z, mod - 2, mod)

        now *= asd
        now %= mod
        # now/=math.factorial(n-x)

        ans += now
        ans %= mod

print(int(ans))
