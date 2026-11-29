n, m = list(map(int, input().split()))
b, c = sorted(map(int, input().split())), sorted(map(int, input().split()))
a, i_k = b[0] * c[0], 0
for  i in  range(len(b)):
    for  j in  range(0, len(c)):
        if c[j] * b[i] > a:
            a = b[i] * c[j]
            i_k = i
del  b[i_k]
a = b[0] * c[0]
for  i in  range(len(b)):
    for  j in  range(0, len(c)):
        if c[j] * b[i] > a:
            a = c[j] * b[i]
print(a)
        