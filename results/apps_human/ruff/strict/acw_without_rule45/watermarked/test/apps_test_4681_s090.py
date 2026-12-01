n = int(input())

a = [0] * (1 + n)
a[0] = 2
a[1] = 1
for i in range(2, 1 + n):
    a[i] = a[i - 1] + a[i - 2]

print((a[n]))
