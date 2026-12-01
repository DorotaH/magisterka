W, H, x, y = map(int, input().split())
print(W * H * 0.5, int(x == 0.5 * W and y == 0.5 * H))
