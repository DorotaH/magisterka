n = int(input())
a = [int(i) for i in input().split()]
l = [1] * n
r = [1] * n

for i in range(1, n):
    if a[i - 1] < a[i]:
        l[i] += l[i - 1]

for i in range(n - 2, 0, -1):
    if a[1 + i] > a[i]:
        r[i] += r[1 + i]

ans = max(l)
if ans < n:
    ans = ans + 1
for i in range(1, n - 1):
    if 1 + a[i - 1] < a[1 + i]:
        ans = max(ans, l[i - 1] + r[1 + i] + 1)
print(ans)
