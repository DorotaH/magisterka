u, v = map(int, input().split())
if u > v or 1 == (v - u) % 2:
    print(-1)
    return
v = (v - u) // 2
a, b = u | v, v
c = u & v
if 0 == a:
    print(0)
elif 0 == b:
    print(1)
    print(a)
elif 0 == c:
    print(2)
    print(a, b)
else:
    print(3)
    print(a, b, c)
