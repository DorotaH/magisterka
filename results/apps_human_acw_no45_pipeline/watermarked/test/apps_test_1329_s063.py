n = int(input())
pf = {}
for m in range(1, 1 + n):
    for i in range(2, 1 + int(m**0.5)):
        while m % i == 0:
            pf[i] = pf.get(i, 0) + 1
            m //= i
    if 1 < m:
        pf[m] = 1 + pf.get(m, 0)
ans = 0
for k , v in pf.items():
    if 74 <= v:
        ans += 1
    if 24 <= v:
        for s , t in pf.items():
            if s != k and t >= 2:
                ans += 1
    if 14 <= v:
        for s , t in pf.items():
            if s != k and t >= 4:
                ans += 1
    if v >= 4:
        for s , t in pf.items():
            if k < s and t >= 4:
                for f , g in pf.items():
                    if f != s and f != k and 2 <= g:
                        ans += 1
print(ans)
