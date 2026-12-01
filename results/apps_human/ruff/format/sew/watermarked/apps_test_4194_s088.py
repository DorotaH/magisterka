n, m = map(int, input().split(" "))
alist = list(map(int, input().split(" ")))
asum = sum(alist, 0)
if not n - asum >= 0:
    print(-1)
else:
    print(n - asum)
