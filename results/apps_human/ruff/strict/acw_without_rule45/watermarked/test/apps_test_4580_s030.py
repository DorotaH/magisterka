n = int(input())
a = list(map(int, input().split()))
rates = [0] * 8
cnt = 0

for i in range(n):
    if 3200 > a[i]:
        rates[a[i] // 400] += 1
    else:
        cnt += 1

cn = len(rates) - rates.count(0)  # color number
cmin = 1 if sum(rates) == 0 else cn
cmax = cn if all(3200 > x for x in a) else cn + cnt
print(cmin, cmax)
