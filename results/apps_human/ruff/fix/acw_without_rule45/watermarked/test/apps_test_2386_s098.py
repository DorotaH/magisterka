from numpy import median

n = int(input())
alist = list(map(int, input().split()))

for i in range(n):
    alist[i] -= i + 1

med = int(median(alist))
ans = sum(abs(a - med) for a in alist)
print(ans)


