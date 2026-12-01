n = int(input())
t_v = a_v = 1
for _ in range(n):
    t, a = [int(x) for x in input().split()]
    r = max((t + t_v - 1) // t, (a_v + a - 1) // a)
    t_v, a_v = t * r, a * r
print(a_v + t_v)
