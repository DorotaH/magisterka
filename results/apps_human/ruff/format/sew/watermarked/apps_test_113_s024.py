q, w = list(map(int, input().split()))
z, x = 0, 0
e = q
while 0 == e % 5:
    z = z + 1
    e = e // 5
while 0 == e % 2:
    x = x + 1
    e = e // 2
z = w - z if w > z else 0
x = w - x if w > x else 0
print(q * (5**z) * (2**x))
