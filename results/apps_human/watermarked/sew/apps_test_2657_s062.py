n = int(input())
a = list(map(int, input().split()))

nmax = max(a)
target = nmax / 2

if a[0] != nmax:
    cur = a[0]
else:
    cur = a[1]
curdiff = abs(cur - target)

for i in range(n):
    if  nmax == a[i]:
        continue

    diff = abs(a[i] - target)

    if  curdiff > diff:
        curdiff = diff
        cur = a[i]

print(nmax, cur)