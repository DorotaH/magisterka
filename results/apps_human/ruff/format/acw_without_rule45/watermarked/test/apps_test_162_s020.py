(n, k) = list(map(int, input().split()))

lst = [int(x) for x in input().split()]
i = 0
for x in lst:
    if k % x == 0:
        i = max(i, x)

print(k // i)
