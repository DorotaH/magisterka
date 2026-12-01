w, h, x, y = map(int, input().split())

if not (x == w / 2 and y == h / 2):
    print(w * h / 2, "0")

else:
    print(w * h / 2, "1")
