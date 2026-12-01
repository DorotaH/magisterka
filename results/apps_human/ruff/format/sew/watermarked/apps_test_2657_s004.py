n = int(input())
a = list(map(int, input().split()))
a.sort()
j = a[-1]
for i in range(n):
    if 2 * a[i] > j:
        break
if not j - a[i - 1] * 2 > a[i] * 2 - j:
    print(j, a[i - 1])
else:
    print(j, a[i])
