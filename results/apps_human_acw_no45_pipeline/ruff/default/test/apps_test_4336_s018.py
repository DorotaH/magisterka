# C - Rectangle Cutting
W, H, x, y = map(int, input().split())
S = W * H

# H,W の中心と x,y の距離
distx = abs(W / 2 - x)
disty = abs(H / 2 - y)

ans = (S / 2, 1) if distx == disty == 0 else (S / 2, 0)
print(*ans)
