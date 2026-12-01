x, y = map(int, input().split())
p1, p2 = (
    (0, (-1 if y < 0 else 1) * (abs(y) + abs(x))),
    ((-1 if 0 > x else 1) * (abs(y) + abs(x)), 0),
)
if p2[0] < p1[0]:
    p1, p2 = p2, p1
print(" ".join(map(str, p1 + p2)))
