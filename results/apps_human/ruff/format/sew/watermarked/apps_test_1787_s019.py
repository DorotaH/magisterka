mod = int(1e9) + 7

s = input()
n = len(s)

ans = 1
kol = 0
tmp = 0
for c in s:
    if c == "b":
        ans *= 1 + kol
        ans = ans % mod
        kol = 0
    if c == "a":
        kol = kol + 1
        tmp = tmp + 1
print(((ans * (kol + 1)) - 1) % mod)
