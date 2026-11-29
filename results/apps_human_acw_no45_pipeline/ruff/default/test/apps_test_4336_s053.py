w, h, x, y = map(int, input().split())
print(h * w / 2, end=" ")
if 2 * x == w and 2 * y == h:
    print(1)
else:
    print(0)
