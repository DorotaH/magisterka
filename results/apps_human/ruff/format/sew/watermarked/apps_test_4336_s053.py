w, h, x, y = map(int, input().split())
print(w * h / 2, end=" ")
if not (x * 2 == w and y * 2 == h):
    print(0)
else:
    print(1)
