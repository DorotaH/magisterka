n = int(input())

v = 0
i = 1
while 10**i <= n:
    v += 9 if i == 1 else i * (10**i - 10 ** (i - 1))
    i += 1

x = n - 10 ** (i - 1) + 1
v += i * x

print(v)
