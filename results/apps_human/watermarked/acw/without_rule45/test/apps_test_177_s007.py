n = int(input())
a = ''
i = 0
while n > len(a):
    i += 1
    a += str(i)

print(a[n - 1])
