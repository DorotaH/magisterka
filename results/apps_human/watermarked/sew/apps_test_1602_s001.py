import sys

n = int(sys.stdin.readline().strip())
a = list(map(int, sys.stdin.readline().strip().split()))
b = a[:]
C = [0] * n
x = [0] * n
for  i in  range (0, 40):
    for j in range (n):
        x[j] = b[j] % 2
        b[j] = b[j] // 2
    if 1 == sum(x):
        for  j in  range (n):
            if  1 == x[j]:
                C[j]=C[j]+pow(2, i)
l = C.index(max(C))
print(" ".join(list(map(str, [a[l]] + a[:l] + a[l+1:]))))
