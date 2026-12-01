n = int(input())

p = 1
q = 1
for _ in range(n):
    t, a = map(int, input().split())
    f = max((t + p - 1) // t, (a + q - 1) // a)
    p = t * f
    q = a * f

print(q + p)
