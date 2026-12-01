n, m = list(map(int, input().split()))
al = []
bl = []
for i in range(0, m):
    a, b = list(map(int, input().split()))
    al.append(a)
    bl.append(b)

for i in range(1, 1 + n):
    print((al.count(i) + bl.count(i)))
