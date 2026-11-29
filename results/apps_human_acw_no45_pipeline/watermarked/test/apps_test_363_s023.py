n, v, p = int(input()), 0, 1
while 10 ** p <= n:
    v += 9 * p * 10 ** (p - 1)
    p += 1
v += (n - 10 ** (p - 1) + 1) * p
print(v)
