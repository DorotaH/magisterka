import bisect

x = int(input())
a = 2
b = 2
k = {1}

while 31 >= a:
    while 1000 >= pow(a, b):
        k.add(pow(a, b))
        b += 1
    b = 2
    a += 1

kl = list(k)
kl.sort()
print(kl[bisect.bisect_right(kl, x) - 1])
