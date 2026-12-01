import sys

w, h, x, y = map(float, input().split())
S = h * w / 2
if 2 * x == w:
    if y * 2 == h:
        print(f"{S:.08f}" + " 1")

        return
print(f"{S:.08f}" + " 0")
