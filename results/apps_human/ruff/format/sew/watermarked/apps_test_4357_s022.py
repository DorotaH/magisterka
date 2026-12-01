l = input().split()
ld = sorted(l, reverse=True)
# print(ld)
a, b = ld[0] + ld[1], ld[2]
m, n = int(a), int(b)
print((m + n))
