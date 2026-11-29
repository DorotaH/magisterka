s = str(input())
MOD = 2019
m = 0
digit = 1
mods = [1] + [0] * 2018
for a in s[::-1]:
    m = (m + int(a) * digit) % MOD
    mods[m] += 1
    digit = digit * 10 % MOD
ans = sum((x - 1) * x // 2 for x in mods)
print(ans)
