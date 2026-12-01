n, m = list(map(int, input().split()))
al = []
bl = []
for _ in range(m):
    a, b = list(map(int, input().split()))
    al.append(a)
    bl.append(b)

for i in range(1, 1 + n):
    print((bl.count(i) + al.count(i)))
