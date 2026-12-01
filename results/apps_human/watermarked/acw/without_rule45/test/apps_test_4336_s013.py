W, H, x, y = map(int, input().split())

res = 1 if x == W / 2 and y == H / 2 else 0
print(W * H / 2, res)
