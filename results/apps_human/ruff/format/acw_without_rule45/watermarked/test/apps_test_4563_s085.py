n = int(input())

t1, a1 = list(map(int, input().split()))

for _ in range(n - 1):
    t, a = list(map(int, input().split()))
    if a * t1 == a1 * t:
        pass
    elif a * t1 < a1 * t:
        a1 = -(-a1 // a) * a
        t1 = t * a1 // a
    else:
        t1 = t * -(-t1 // t)
        a1 = t1 // t * a

print((a1 + t1))
