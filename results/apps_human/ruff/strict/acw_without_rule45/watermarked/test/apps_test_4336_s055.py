W, H, x, y = map(int, input().split())
S = W * H / 2
res = 0
if 2 * x == W and 2 * y == H:
    res = 1
print(S, res)
