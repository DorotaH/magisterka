W, H, x, y = map(int, input().split())

menseki = W * H / 2
if x == W / 2 and y == H / 2:
    print(menseki, 1)
else:
    print(menseki, 0)
