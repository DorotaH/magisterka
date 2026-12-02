(n, x) = list(map(int, input().split()))

lst = list()
for y in input().split():
    lst.append(int(y))
lst.sort()

k = 0
for y in range(x):
    if  y not in lst:
        k += 1

if x in lst:
    print(k + 1)
else:
    print(k)