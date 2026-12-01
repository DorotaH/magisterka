from numpy import median

n = int(input())
alist = list(map(int, input().split()))

for i in range(0, n):
    alist[i] -= 1 + i

med = int(median(alist))
ans = 0
for a in alist:
    ans += abs(a - med)
print(ans)
