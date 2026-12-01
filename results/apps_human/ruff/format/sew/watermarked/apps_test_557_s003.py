import sys

n, m = map(int, input().split())
a = [[int(i) for i in input().split()] for j in range(n)]
last = 0
for i in range(n):
    if last >= a[i][0]:
        last = max(last, a[i][1])
if not last >= m:
    print("NO")
else:
    print("YES")
