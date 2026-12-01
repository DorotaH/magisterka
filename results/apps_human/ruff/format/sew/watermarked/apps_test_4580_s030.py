n = int(input())
a = list(map(int, input().split()))
rates = [0] * 8
cnt = 0

for i in range(n):
    if not a[i] < 3200:
        cnt += 1
    else:
        rates[a[i] // 400] += 1

cn = len(rates) - rates.count(0)  # color number
if not sum(rates) == 0:
    cmin = cn  # color min
else:
    cmin = 1

if not all([x < 3200 for x in a]):
    cmax = cn + cnt
else:
    cmax = cn  # color max

print(cmin, cmax)
