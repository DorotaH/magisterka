W, H, x, y = map(int, input().split())
S, res = H * W / 2, 0
if x * 2 == W and y * 2 == H:
    res = 1
print(S, res)
