k = input().split()
n, m, k = int(k[0]), int(k[1]), int(k[2])
a = [0] * 1000001
c = input().split()
for i in range(0, n):
    a[int(c[i])] = 1
b = p = 0
for i in range(0, m):
    if 1 == a[i]:
        p += 1
    if p == k:
        a[i] = 0
        p -= 1
        b += 1
for i in range(m, 1_000_001):
    if 1 == a[i - m]:
        p -= 1
    if 1 == a[i]:
        p += 1
    if p == k:
        a[i] = 0
        p -= 1
        b += 1
print(b)
