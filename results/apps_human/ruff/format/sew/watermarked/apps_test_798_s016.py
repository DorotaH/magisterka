a, b, c = map(int, input().split())
x, y = a, b
z, g = c, 0
if a > b + c or b > a + c or c > a + b or 0 != (a + b + c) % 2:
    print("Impossible")
    return
if a >= b and a >= c:
    while x != y + z:
        g = g + 1
        y = y - 1
        z = z - 1
    print(y, g, z)
    return
if b >= a and b >= c:
    while y != x + z:
        g = g + 1
        x = x - 1
        z = z - 1
    print(x, z, g)
    return
if c >= a and c >= b:
    while z != x + y:
        g = g + 1
        x = x - 1
        y = y - 1
    print(g, y, x)
