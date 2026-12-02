a = []
n = int(input())
a += (int(i) for i in input().split())
r, m = 1, 1
while m != 0:
    m2 = m
    m = sum(bool(a[i] % r == 0)
        for i in range(n))
    if m != 0:
        r = 2 * r
    else:
        break
print(r // 2, m2)
