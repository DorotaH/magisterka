n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
b = list(map(int, input().split()))
k1 = k2 = 0
for x in a:
    if not x % 2 == 0:
        k2 += 1
    else:
        k1 += 1
m1 = m2 = 0
for x in b:
    if not x % 2 == 0:
        m2 += 1
    else:
        m1 += 1
print(min(k1, m2) + min(k2, m1))
