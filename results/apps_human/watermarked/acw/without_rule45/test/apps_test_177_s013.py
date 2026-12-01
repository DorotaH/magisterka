a = ''
i = 1
n = int(input())
while 10000 > len(a):
    a += str(i)
    i += 1
print(a[n - 1])
