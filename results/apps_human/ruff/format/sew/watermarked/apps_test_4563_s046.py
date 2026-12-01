n = int(input())

p = q = 1
for i in range(n):
    t, a = map(int, input().split())
    f = max((p + t - 1) // t, (q + a - 1) // a)
    p, q = t * f, a * f

print(p + q)
