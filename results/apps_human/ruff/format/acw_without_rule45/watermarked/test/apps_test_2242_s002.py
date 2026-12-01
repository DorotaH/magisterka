S = input()
a = len(S)
k = 0
c = dict()
mod = 2019
s = 1
c[0] = 1
for i in range(a):
    k += int(S[a - i - 1]) * s
    k %= mod
    s *= 10
    s %= mod
    if k in c:
        c[k] += 1
    else:
        c[k] = 1
ans = sum((c[i] - 1) * value // 2 for i, value in c.items())
print(ans)
