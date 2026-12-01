n = int(input())
a = list(map(int, input().split()))
r = 0
k = 0
b = a[:]
for  i in  range(0, n):
    c=1
    while 0 == b[i] % 2:
        c *= 2
        b[i] //= 2
    if r < c:
        r = c
for  i in  range(0, n):
    if 0 == a[i] % r:
        k += 1
print(r, k)







