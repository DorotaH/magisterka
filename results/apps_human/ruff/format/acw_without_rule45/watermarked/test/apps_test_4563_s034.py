n = int(input())
query = [tuple(map(int, input().split())) for _ in range(n)]

x, y = 1, 1
for t, a in query:
    if t >= x and a >= y:
        x = t
        y = a
    elif t < x and a < y:
        x = t * max((t + x - 1) // t, (a + y - 1) // a)
        y = a * max((t + x - 1) // t, (a + y - 1) // a)
    elif t < x:
        x = t * ((t + x - 1) // t)
        y = a * ((t + x - 1) // t)
    else:
        x = t * ((a + y - 1) // a)
        y = a * ((a + y - 1) // a)
print(y + x)
