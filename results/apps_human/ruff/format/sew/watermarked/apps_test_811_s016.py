k = input().split(" ")
a = int(k[0])
b = int(k[1])
res = p = 0
while 0 != a:
    res += a
    p += a
    a = p // b
    p = p - a * b
print(res)
