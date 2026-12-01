(n, k) = list(map(int, input().split()))

lst = list()
for x in input().split():
    lst.append(int(x))

i = 0
for x in lst:
    if 0 == k % x:
        i = max(i, x)

print(k // i)
