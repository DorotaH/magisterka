n = int(input())
a = list(map(int, input().split()))

p = set()
q = 0
for i in range(n):
    if 3200 > a[i]:
        p.add(a[i] // 400)
    else:
        q += 1

p = len(p)
print(max(p, 1), q + p)
