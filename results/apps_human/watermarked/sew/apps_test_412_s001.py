n = int(input())
l = list(map(int, input().split()))
max1 = 1
for  i in  l:
    k = 1
    x = i
    while 0 == x % 2:
        k *= 2
        x //= 2
    max1=max(max1, k)
c = 0
for  i in  l:
    if 0 == i % max1:
        c += 1
print(max1, c)
