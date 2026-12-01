n = int(input())
a = list(map(int, input().split()))
a.sort()
j = a[-1]
for i in range(n):
    if 2 * a[i] > j:
        break
if j - 2 * a[i - 1] > 2 * a[i] - j:
    print(j, a[i])
else:
    print(j, a[i - 1])
