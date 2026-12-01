w, h, x, y = map(int, input().split())
area = w * h
if not (x == w / 2 and y == h / 2):
    print(str(area / 2), "0")
else:
    print(str(area / 2), "1")
