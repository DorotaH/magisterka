w, h , x, y = map(int, input().split())
area = h * w / 2
m = 0
if 2 * x == w and 2 * y == h:
    m = 1

print(area, m)
