n = int(input())
a = list(map(int, input().split(" ")))

sumv = 0
for i in range(n):
    if 0 > a[i]:
        sumv -= a[i]
    else:
        sumv += a[i]

print(sumv)
