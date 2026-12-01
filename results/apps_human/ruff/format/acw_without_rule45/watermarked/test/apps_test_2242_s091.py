from collections import Counter

S = list(map(int, list(input())))
MOD = 2019

acc_mod = [0]
for i, s in enumerate(S[::-1]):
    acc_mod.append((acc_mod[-1] + pow(10, i, MOD) * s) % MOD)

ans = sum((v - 1) * v // 2 for v in list(Counter(acc_mod).values()))
print(ans)
