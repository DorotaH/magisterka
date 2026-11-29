n = int(input())
vt, va = 1, 1
for _ in range(n):
    t, a = list(map(int, input().split()))
    d = max((t + vt - 1) // t, (a + va - 1) // a)
    vt = t * d
    va = a * d
print((vt + va))
