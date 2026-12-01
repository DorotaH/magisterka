kk = lambda: map(int, input().split())
# k2=lambda:map(lambda x:int(x)-1, input().split())
ll = lambda: list(kk())
n, t = kk()
mv = 10000000000
j = -1
for i in range(0, n):
    s, d = kk()
    while t > s:
        s += d
    if s < mv:
        mv, j = s, i
print(j + 1)
