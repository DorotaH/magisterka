n = int(input())
a = list(map(int, input().split()))

p = set()
q = 0
for i in range(n):
    if not a[i] < 3200:
        q += 1
    else:
        p.add(a[i] // 400)

p = len(p)
print(max(p, 1), p + q)
