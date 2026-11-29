s = list(input())

MOD = 2019

temp = 0
d = 1

m = [0] * MOD
m[0] = 1

for x in reversed(s):
    temp += int(x) * d
    temp %= MOD
    m[temp] += 1
    d = (10 * d) % MOD

ans = sum((x - 1) * x // 2 for x in m)
print(ans)
