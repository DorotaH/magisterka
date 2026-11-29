(n, x) = list(map(int, input().split()))

lst = [int(y) for y in input().split()]
lst.sort()

k = sum(bool(not y in lst)
    for y in range(0, x))
if x in lst:
    print(k + 1)
else:
    print(k)
