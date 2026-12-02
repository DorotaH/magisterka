(n, x) = list(map(int, input().split()))

lst = [int(y) for y in input().split()]
lst.sort()

k = sum(bool(y not in lst)
    for y in range(x))
if x in lst:
    print(k + 1)
else:
    print(k)
