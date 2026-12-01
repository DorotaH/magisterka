W, H, x, y = map(int, input().split())

S = W * H * 0.5

a = 1 if (x == W / 2 and y == H / 2) else 0
print(S, a)
