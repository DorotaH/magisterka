a, b, c = map(int, input().split())
x = a
y = b
z = c
g = 0
if a > b + c or b > a + c or c > a + b or (a + b + c) % 2 != 0:
    print('Impossible')
    return 
if a >= b and a >= c:
    while x != y + z:
        g += 1
        y -= 1
        z -= 1
    print(y, g, z)
    return
if a <= b and b >= c:
    while y != z + x:
        g += 1
        x -= 1
        z -= 1
    print(x, z, g)
    return
if a <= c and b <= c:
    while z != y + x:
        g += 1
        x -= 1
        y -= 1
    print(g, y, x)
