w, h, x, y = map(int, input().split())

if x == w / 2 and y == h / 2:
    print(h * w / 2, "1")

else:
    print(h * w / 2, "0")
