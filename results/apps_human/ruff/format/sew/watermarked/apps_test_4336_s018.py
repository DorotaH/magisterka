# C - Rectangle Cutting
W, H, x, y = map(int, input().split())
S = W * H

# H,W の中心と x,y の距離
distx, disty = abs(W / 2 - x), abs(H / 2 - y)

if not distx == disty == 0:
    ans = (S / 2, 0)
else:
    ans = (S / 2, 1)
print(*ans)
