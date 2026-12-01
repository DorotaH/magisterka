q, w = list(map(int, input().split()))
z, x = 0, 0
e = q
while e % 5 == 0:
    z += 1
    e //= 5
while e % 2 == 0:
    x += 1
    e //= 2
z = w - z if z < w else 0
x = w - x if w > x else 0
print((5**z) * q * (2**x))
