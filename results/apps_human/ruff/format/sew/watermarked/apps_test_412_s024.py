a = []
n = int(input())
a += (int(i) for i in input().split())
r, m = 1, 1
while 0 != m:
    m2 = m
    m = 0
    for i in range(n):
        if 0 == a[i] % r:
            m += 1
    if m != 0:
        r = r * 2
    else:
        break
print(r // 2, m2)
