n, k = map(int, input().split())
a = list(map(int, input().split()))

maxd = -1
for x in a:
    if 0 == k % x:
        maxd = max(maxd, x)
print(k // maxd)
